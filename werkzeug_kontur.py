#!/usr/bin/env python
"""Foto eines Werkzeugs auf einer ChArUco-Rahmenkachel -> Kontur in mm als DXF und SVG.

Ablauf: Kachel an den Marker-IDs erkennen -> Homographie mm<->Pixel aus den ChArUco-Ecken ->
Foto auf echten Massstab entzerren -> Werkzeug in der freien Mitte freistellen -> Kontur
(optional Offset, Parallaxe-Korrektur) -> DXF/SVG in mm, Ursprung links unten.

    python werkzeug_kontur.py foto.jpg --hoehe 25 --offset 1.0 --ausrichten
    python werkzeug_kontur.py foto.jpg --raster 4x3 --leer 5,6 --hoehe 25   # 3D-Module im Raster

Grenzen: Die Entzerrung gilt fuer die Kachelebene. Alles, was hoeher liegt, erscheint vergroessert
(Parallaxe). --hoehe rechnet das fuer prismatische Werkzeuge heraus (braucht die Brennweite,
EXIF oder --f35); je weiter weg und je laenger die Brennweite, desto kleiner der Fehler.
Linsenverzeichnung wird nicht korrigiert (Handy-JPEGs sind meist schon entzerrt).
"""
import argparse
import math
import sys
from dataclasses import dataclass, field
from pathlib import Path

import cv2
import numpy as np
from shapely import affinity
from shapely.geometry import Polygon

import charuco_kacheln as ck

S76_INNEN = (258.0, 164.0)  # Tanos Systainer3 S 76, Innenmass mm
MIN_CORNERS = 8
ROI_INSET_MM = 3.0   # Abstand der Auswertefläche vom Ring
BG_BAND_MM = 12.0    # Randstreifen der freien Mitte, aus dem der Hintergrund geschaetzt wird


@dataclass
class Messung:
    tile: str
    n_corners: int
    rms_mm: float
    mm_per_px: float
    polygon: Polygon                 # Kachel-mm, y nach unten, Ursprung links oben auf der Kachel
    cam_height: float | None = None
    warnings: list = field(default_factory=list)
    rectified: np.ndarray | None = None
    roi_px: tuple | None = None
    origin: tuple = (0.0, 0.0)       # mm-Position von Pixel (0,0) des entzerrten Bildes


def load_image(path):
    """BGR-Bild (EXIF-Drehung angewendet) und Brennweite 35mm-aequivalent oder None."""
    from PIL import Image, ImageOps
    im = Image.open(path)
    f35 = None
    try:
        v = im.getexif().get_ifd(0x8769).get(0xA405)  # FocalLengthIn35mmFilm
        f35 = float(v) if v else None
    except Exception:
        pass
    im = ImageOps.exif_transpose(im).convert("RGB")
    return cv2.cvtColor(np.asarray(im), cv2.COLOR_RGB2BGR), f35


def find_tiles(bgr, square, prof=ck.A3):
    """{kachel: (objpts mm Nx2, imgpts px Nx2)} fuer alle Kacheln mit genug Ecken."""
    gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
    mc, mi, _ = cv2.aruco.ArucoDetector(ck.dictionary(), cv2.aruco.DetectorParameters()).detectMarkers(gray)
    found = {}
    if mi is None:
        return found
    seen = {int(i) // prof.n_markers for i in mi.ravel()}
    for t in sorted(x for x in seen if x < prof.max_tiles):
        board = ck.make_board(t, square, prof)
        cc, ci, _, _ = cv2.aruco.CharucoDetector(board).detectBoard(gray, markerCorners=mc, markerIds=mi)
        if cc is None or len(cc) < MIN_CORNERS:
            continue
        obj = board.getChessboardCorners()[ci.ravel()][:, :2]
        found[t] = (obj.astype(np.float64), cc.reshape(-1, 2).astype(np.float64))
    return found


def fit_homography(obj, img):
    """H: mm -> px; RMS-Fehler in mm (rueckwaerts gerechnet)."""
    H, inl = cv2.findHomography(obj, img, cv2.RANSAC, 2.0)
    back = cv2.perspectiveTransform(img.reshape(-1, 1, 2), np.linalg.inv(H)).reshape(-1, 2)
    err = np.linalg.norm(back - obj, axis=1)
    return H, float(np.sqrt(np.mean(err ** 2)))


def camera_height_and_nadir(obj, img, K):
    """Kamerahoehe ueber der Kachel (mm) und Fusspunkt der Kamera in Kachel-mm."""
    ok, rvec, tvec = cv2.solvePnP(np.c_[obj, np.zeros(len(obj))], img, K, None, flags=cv2.SOLVEPNP_IPPE)
    R, _ = cv2.Rodrigues(rvec)
    C = (-R.T @ tvec).ravel()
    return abs(C[2]), C[:2]


def estimate_background(lab, band):
    """Quadratisches Helligkeits-/Farbmodell aus dem Randstreifen (faengt Lichtverlauf und Vignette ab)."""
    h, w = band.shape
    yy, xx = np.mgrid[0:h, 0:w]
    X = np.stack([np.ones_like(xx, float), xx / w, yy / h, (xx / w) ** 2, xx * yy / (w * h), (yy / h) ** 2], -1)
    idx = np.flatnonzero(band.ravel())[::7]
    A = X.reshape(-1, 6)[idx]
    out = np.empty_like(lab)
    for ch in range(3):
        y = lab[..., ch].ravel()[idx]
        keep = np.ones(len(y), bool)
        for _ in range(3):  # Ausreisser (Werkzeug im Randstreifen) abwerfen
            coef = np.linalg.lstsq(A[keep], y[keep], rcond=None)[0]
            res = y - A @ coef
            sig = 1.4826 * np.median(np.abs(res[keep] - np.median(res[keep]))) + 0.5
            keep = np.abs(res) < 3 * sig
        out[..., ch] = X @ coef
    return out


def segment(rect_bgr, roi, s, schwelle):
    """Maske (uint8 0/255) des Werkzeugs in der Auswertefläche + Warnungen."""
    x0, y0, x1, y1 = roi
    crop = rect_bgr[y0:y1, x0:x1]
    lab = cv2.cvtColor(crop.astype(np.float32) / 255, cv2.COLOR_BGR2Lab)
    band = np.ones(lab.shape[:2], bool)
    k = int(BG_BAND_MM * s)
    band[k:-k, k:-k] = False
    bg = estimate_background(lab, band)
    dl, da, db = (lab - bg).transpose(2, 0, 1)
    d = np.sqrt((0.6 * dl) ** 2 + da ** 2 + db ** 2)  # L schwaecher: Schatten sind vor allem dunkler
    d = cv2.GaussianBlur(d, (0, 0), 0.3 * s)
    # Grob: alles ueber dem Mindestabstand (ohne Werkzeug bleibt es leer). Fein: Kante dort, wo d die Haelfte des
    # lokalen Maximums erreicht (Halbwert), damit Unschaerfe die Kontur nicht aufblaeht; gilt je Kantenstelle,
    # also auch bei Werkzeugen mit dunklen und hellen Teilen.
    tmin = schwelle if schwelle else 6.0
    kr = int(1.5 * s)
    local_max = cv2.dilate(d, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * kr + 1, 2 * kr + 1)))
    t = tmin
    mask = ((d > tmin) & (d > 0.5 * local_max)).astype(np.uint8) * 255
    r = max(1, int(0.4 * s))
    ker = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, ker)
    r2 = max(1, int(1.0 * s))
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r2 + 1, 2 * r2 + 1)))
    inv = mask.copy()  # Loecher fuellen: Flutfuellung vom Rand, was nicht erreicht wird, ist Loch
    pad = cv2.copyMakeBorder(inv, 1, 1, 1, 1, cv2.BORDER_CONSTANT, value=0)
    ff = pad.copy()
    cv2.floodFill(ff, None, (0, 0), 128)
    mask = (ff[1:-1, 1:-1] != 128).astype(np.uint8) * 255
    n, lbl, stats, _ = cv2.connectedComponentsWithStats(mask)
    warn = []
    if n < 2:
        raise RuntimeError("Kein Werkzeug gefunden (Schwelle zu hoch, Werkzeug zu hell oder nicht in der freien Mitte?)")
    i = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
    mask = ((lbl == i) * 255).astype(np.uint8)
    x, y, w, h = stats[i, :4]
    if x <= 0 or y <= 0 or x + w >= mask.shape[1] or y + h >= mask.shape[0]:
        warn.append("Werkzeug (oder Schatten) beruehrt den Rand der freien Mitte, Kontur evtl. abgeschnitten")
    if stats[i, cv2.CC_STAT_AREA] > 0.6 * mask.size:
        warn.append("Maske fuellt >60 % der freien Mitte, vermutlich falsche Kachel (voll statt rahmen) oder starker Schatten")
    return mask, warn, t


def remove_parallax(mask, nadir_px, Z, h):
    """Footprint F = Schnitt aller um 1/lambda geschrumpften Kopien der Maske (lambda 1..Z/(Z-h)), Zentrum = Kamerafusspunkt."""
    k = Z / (Z - h)
    out = mask.copy()
    cx, cy = nadir_px
    for lam in np.linspace(1, k, 8)[1:]:
        a = 1 / lam
        M = np.array([[a, 0, cx * (1 - a)], [0, a, cy * (1 - a)]], np.float64)
        out &= cv2.warpAffine(mask, M, mask.shape[::-1], flags=cv2.INTER_NEAREST, borderValue=0)
    return out


def measure(bgr, square=ck.SQUARE, hoehe=0.0, f35=None, res=8.0, schwelle=None, K=None, raster=None, leer=()):
    """Kern: Foto -> Messung (Polygon in mm). `res` = Pixel je mm im entzerrten Bild.

    raster=None: eine A3-Rahmenkachel, Koordinaten = Kachel-mm.
    raster=(spalten, zeilen): 3D-Module im Raster, Modul t liegt bei (t % spalten, t // spalten);
    `leer` = Modulnummern ohne Muster (dort liegt das Werkzeug). Alle sichtbaren Module liefern Ecken,
    Koordinaten = Raster-mm ab Ecke von Modul 0.
    """
    if raster is None:
        found = find_tiles(bgr, square, ck.A3)
        if not found:
            raise RuntimeError("Keine ChArUco-Kachel erkannt (ganze Kachel im Bild? scharf? nicht ueberbelichtet?)")
        tile = max(found, key=lambda t: len(found[t][0]))
        obj, img = found[tile]
        blank, label, inset = ck.blank_rect(square), f"T{tile}", ROI_INSET_MM
    else:
        cols, rows = raster
        pitch = ck.MODUL_PITCH * square / ck.SQUARE          # Druckschrumpf wirkt auf Muster und Raster gleich
        off = (pitch - ck.MODUL.cols * square) / 2            # Muster mittig im Modul (12,5 mm Rand)
        found = {t: v for t, v in find_tiles(bgr, square, ck.MODUL).items() if t < cols * rows and t not in leer}
        if not found:
            raise RuntimeError("Kein Modul des Rasters erkannt (--raster/--leer passen nicht zum Foto?)")
        obj = np.vstack([o + np.array([(t % cols) * pitch + off, (t // cols) * pitch + off]) for t, (o, _) in sorted(found.items())])
        img = np.vstack([i for _, (_, i) in sorted(found.items())])
        cells = [(t % cols, t // cols) for t in leer]
        if not cells:
            raise RuntimeError("--leer fehlt: welche Module sind unbedruckt (Werkzeugflaeche)?")
        blank = (min(c for c, _ in cells) * pitch, min(r for _, r in cells) * pitch,
                 (max(c for c, _ in cells) + 1) * pitch, (max(r for _, r in cells) + 1) * pitch)
        label = "Module " + ",".join(f"T{t}" for t in sorted(found))
        inset = off + 1.5  # weisser Modulrand mit den Keys gehoert nicht zur Werkzeugflaeche
    H, rms = fit_homography(obj, img)
    warns = []
    if rms > 0.5:
        warns.append(f"Ecken-Fehler {rms:.2f} mm ist hoch (Papier wellig/Module verschoben, unscharf, Verzeichnung?)")
    bx0, by0, bx1, by1 = blank
    # Entzerrt wird nur die freie Flaeche; Pixel (0,0) = (bx0, by0) in mm
    Sc = np.array([[res, 0, -bx0 * res], [0, res, -by0 * res], [0, 0, 1.0]])
    size = (int((bx1 - bx0) * res), int((by1 - by0) * res))
    rect = cv2.warpPerspective(bgr, Sc @ np.linalg.inv(H), size, flags=cv2.INTER_LINEAR)
    ins = int(inset * res)
    roi = (ins, ins, size[0] - ins, size[1] - ins)
    mask, w2, t = segment(rect, roi, res, schwelle)
    warns += w2
    cam_h = None
    if K is None and f35:
        f = f35 / 43.2666 * math.hypot(bgr.shape[1], bgr.shape[0])
        K = np.array([[f, 0, bgr.shape[1] / 2], [0, f, bgr.shape[0] / 2], [0, 0, 1]])
    if K is not None:
        cam_h, nadir = camera_height_and_nadir(obj, img, K)
    if hoehe > 0:
        if cam_h is None:
            raise RuntimeError("--hoehe braucht die Brennweite: --f35 <mm> angeben (EXIF fehlt im Foto)")
        if cam_h < 2 * hoehe:
            raise RuntimeError(f"Kamerahoehe {cam_h:.0f} mm ist zu klein fuer Werkzeughoehe {hoehe} mm")
        nad = (nadir - np.array([bx0, by0])) * res - np.array(roi[:2])
        mask = remove_parallax(mask, nad, cam_h, hoehe)
    cs, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    c = max(cs, key=cv2.contourArea).reshape(-1, 2).astype(float)
    pts = (c + np.array(roi[:2])) / res + np.array([bx0, by0])
    poly = Polygon(pts).buffer(0.5 / res).simplify(0.12)  # Pixelmitten -> Pixelrand; 0,12 mm = knapp ein Pixel Treppenstufe
    mm_px = 1 / float(np.sqrt(abs(np.linalg.det(H[:2, :2]))))
    return Messung(label, len(obj), rms, mm_px, poly, cam_h, warns, rect, roi, origin=(bx0, by0))


def to_output_frame(poly, ausrichten):
    """y nach oben, optional laengste Seite der Huelle auf X, Ursprung = untere linke Ecke."""
    p = affinity.scale(poly, yfact=-1, origin=(0, 0))
    if ausrichten:
        r = list(p.minimum_rotated_rectangle.exterior.coords)
        e = max(((r[i + 1][0] - r[i][0], r[i + 1][1] - r[i][1]) for i in range(2)), key=lambda v: math.hypot(*v))
        p = affinity.rotate(p, -math.degrees(math.atan2(e[1], e[0])), origin="centroid")
    x0, y0, *_ = p.bounds
    return affinity.translate(p, -x0, -y0)


def offset_polygon(p, off):
    q = p.buffer(off, resolution=16, join_style=1).simplify(0.05)
    return max(q.geoms, key=lambda g: g.area) if q.geom_type == "MultiPolygon" else q


def write_dxf(path, layers):
    import ezdxf
    doc = ezdxf.new("R2010")
    doc.units = 4  # mm
    msp = doc.modelspace()
    for (name, color), poly in layers:
        doc.layers.add(name, color=color)
        msp.add_lwpolyline(list(poly.exterior.coords)[:-1], close=True, dxfattribs={"layer": name})
    doc.saveas(path)


def write_svg(path, layers):
    minx, miny, maxx, maxy = layers[-1][1].bounds
    H = maxy
    paths = []
    for (name, color), poly in layers:
        d = "M" + " L".join(f"{x:.3f},{H - y:.3f}" for x, y in list(poly.exterior.coords)[:-1]) + " Z"
        col = {1: "#d00", 5: "#06c"}.get(color, "#000")
        paths.append(f'<path id="{name}" d="{d}" fill="none" stroke="{col}" stroke-width="0.2"/>')
    w = maxx
    Path(path).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.2f}mm" height="{H:.2f}mm" viewBox="0 0 {w:.3f} {H:.3f}">\n'
        + "\n".join(paths) + "\n</svg>\n", encoding="utf-8")


def write_debug(path, m, polys_tile, res):
    img = m.rectified.copy()
    for poly, col in polys_tile:
        pts = ((np.array(poly.exterior.coords) - np.array(m.origin)) * res).astype(np.int32)
        cv2.polylines(img, [pts], True, col, max(2, int(0.35 * res)), cv2.LINE_AA)
    x0, y0, x1, y1 = m.roi_px
    cv2.rectangle(img, (x0, y0), (x1, y1), (160, 160, 160), 1)
    sc = 1800 / img.shape[1]
    cv2.imwrite(str(path), cv2.resize(img, None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 90])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("foto")
    ap.add_argument("--offset", type=float, default=0.0, help="Zugabe in mm rundum (Spiel fuer die Tasche), z. B. 1.0")
    ap.add_argument("--hoehe", type=float, default=0.0, help="Werkzeughoehe in mm (Messschieber) fuer die Parallaxe-Korrektur")
    ap.add_argument("--f35", type=float, help="Brennweite 35mm-aequivalent, falls nicht im EXIF")
    ap.add_argument("--quadrat", type=float, default=ck.SQUARE, help="Gemessene Quadratgroesse in mm nach dem Druck (Soll 25)")
    ap.add_argument("--raster", help="3D-Module im Raster, z. B. 5x4 (Spalten x Zeilen); ohne Angabe: A3-Rahmenkachel")
    ap.add_argument("--leer", help="Nummern der unbedruckten Module (Werkzeugflaeche), z. B. 7,8; nur mit --raster")
    ap.add_argument("--aufloesung", type=float, default=8.0, help="Pixel je mm im entzerrten Bild")
    ap.add_argument("--schwelle", type=float, help="Mindest-Farbabstand (Delta E) Werkzeug/Hintergrund, Standard 6")
    ap.add_argument("--ausrichten", action="store_true", help="Laengste Seite parallel zur X-Achse drehen")
    ap.add_argument("--ausgabe", help="Ausgabeordner (Standard: neben dem Foto)")
    a = ap.parse_args()

    foto = Path(a.foto)
    out = Path(a.ausgabe) if a.ausgabe else foto.parent
    out.mkdir(parents=True, exist_ok=True)
    bgr, f35 = load_image(foto)
    try:
        raster = tuple(int(x) for x in a.raster.lower().split("x")) if a.raster else None
        leer = [int(x) for x in a.leer.split(",")] if a.leer else []
        m = measure(bgr, a.quadrat, a.hoehe, a.f35 or f35, a.aufloesung, a.schwelle, raster=raster, leer=leer)
    except RuntimeError as e:
        sys.exit(f"FEHLER: {e}")
    layers = [(("KONTUR", 1), to_output_frame(m.polygon, a.ausrichten))]
    if a.offset:
        layers.append((("KONTUR_OFFSET", 5), offset_polygon(layers[0][1], a.offset)))
        # Offset-Kontur fuer Ursprung links unten erneut verschieben, KONTUR um dieselbe Zugabe versetzt
        ox, oy, *_ = layers[1][1].bounds
        layers = [(n, affinity.translate(p, -ox, -oy)) for n, p in layers]
    stem = out / foto.stem
    write_dxf(str(stem) + "_kontur.dxf", layers)
    write_svg(str(stem) + "_kontur.svg", layers)
    dbg = [(m.polygon, (0, 200, 0))]
    if a.offset:
        dbg.append((offset_polygon(m.polygon, a.offset), (255, 120, 0)))
    write_debug(str(stem) + "_debug.jpg", m, dbg, a.aufloesung)

    final = layers[-1][1]
    mr = final.minimum_rotated_rectangle.exterior.coords
    L, B = sorted((math.dist(mr[0], mr[1]), math.dist(mr[1], mr[2])), reverse=True)
    print(f"{m.tile}, {m.n_corners} Ecken, Ecken-Fehler {m.rms_mm:.2f} mm RMS, {m.mm_per_px:.3f} mm/px im Foto")
    if m.cam_height:
        print(f"Kamerahoehe ca. {m.cam_height:.0f} mm" + ("" if a.hoehe else "  (Parallaxe nicht korrigiert, --hoehe nutzen)"))
    print(f"Kontur {layers[0][1].area:.0f} mm2" + (f", mit Offset {a.offset:g} mm: {final.area:.0f} mm2" if a.offset else "")
          + f"; Huelle {L:.1f} x {B:.1f} mm")
    fit = (L <= S76_INNEN[0] and B <= S76_INNEN[1])
    print(f"S 76 innen {S76_INNEN[0]:g} x {S76_INNEN[1]:g}: " + ("passt" if fit else "passt NICHT in eine Box (Platz fuer Wand/Rand fehlt noch)"))
    for w in m.warnings:
        print("WARNUNG:", w)
    print(f"Geschrieben: {stem}_kontur.dxf, _kontur.svg, _debug.jpg")


if __name__ == "__main__":
    main()
