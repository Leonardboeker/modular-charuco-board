#!/usr/bin/env python
"""Selbstcheck: (1) Board-PDFs erkennbar und 100 % massstabsgetreu, (2) Pipeline misst ein bekanntes
Rechteck aus einem synthetischen, perspektivisch verzerrten Foto (flach und mit Parallaxe).

    python selftest.py [--foto-schreiben]   # schreibt beispiel/probefoto_synthetisch_*.jpg
"""
import math
import sys
from pathlib import Path

import cv2
import numpy as np
import pypdfium2 as pdfium
from shapely import affinity
from shapely.geometry import Polygon

import charuco_kacheln as ck
import werkzeug_kontur as wk

HERE = Path(__file__).parent
fails = []


def check(name, ok, info=""):
    print(("OK    " if ok else "FEHLER"), name, info)
    if not ok:
        fails.append(name)


def render_page(pdf, i, dpi):
    return np.array(pdf[i].render(scale=dpi / 72).to_pil().convert("RGB"))


def test_pdfs():
    for mode, n_corners in (("rahmen", 48), ("voll", 150)):
        pdf = pdfium.PdfDocument(HERE / "pdf" / f"charuco_A3_{mode}_T0-T8.pdf")
        w, h = pdf[0].get_size()
        check(f"{mode}: Seitengroesse A3 quer", abs(w / 72 * 25.4 - 420) < 0.2 and abs(h / 72 * 25.4 - 297) < 0.2, f"{w / 72 * 25.4:.2f} x {h / 72 * 25.4:.2f} mm")
        for t in range(9):
            img = render_page(pdf, t, 200)
            found = wk.find_tiles(cv2.cvtColor(img, cv2.COLOR_RGB2BGR), ck.SQUARE)
            if set(found) != {t}:
                check(f"{mode} T{t}: nur eigene Kachel erkannt", False, f"erkannt: {sorted(found)}")
                continue
            obj, px = found[t]
            H, rms = wk.fit_homography(obj, px)
            px_per_mm = 200 / 25.4
            scale = 1 / wk.np.sqrt(abs(np.linalg.det(H[:2, :2]))) * px_per_mm  # soll 1,000
            check(f"{mode} T{t}: {len(obj)} Ecken, Massstab", len(obj) == n_corners and abs(scale - 1) < 0.001 and rms < 0.05,
                  f"Massstab {scale:.5f}, RMS {rms:.3f} mm")


def a3_texture(tile=0):
    pdf = pdfium.PdfDocument(HERE / "pdf" / "charuco_A3_rahmen_T0-T8.pdf")
    dpi = 300
    ox, oy = (ck.PAGE_W - ck.COLS * ck.SQUARE) / 2, (ck.PAGE_H - ck.ROWS * ck.SQUARE) / 2
    return render_page(pdf, tile, dpi), dpi / 25.4, (-ox, -oy)  # Textur, px/mm, mm-Position von Pixel (0,0)


def module_texture(cols, rows, leer, res=8.0, seed=3):
    """Mosaik aus 3D-Modulen (schwarze Einlage aus der STL-Geometrie), jedes Modul 0,2 mm zufaellig verschoben."""
    import modul_3d as m3
    rng = np.random.default_rng(seed)
    pitch = m3.PITCH
    img = np.full((int(rows * pitch * res), int(cols * pitch * res)), 255, np.uint8)
    for t in range(cols * rows):
        if t in leer:
            continue
        sec, _ = m3.black_section(t)
        dx, dy = rng.uniform(-0.2, 0.2, 2)
        ox, oy = (t % cols) * pitch + dx, (t // cols) * pitch + dy
        polys = [np.round(np.c_[(p[:, 0] + ox) * res, ((pitch - p[:, 1]) + oy) * res] * 16).astype(np.int32) for p in sec.to_polygons()]
        cv2.fillPoly(img, polys, 0, cv2.LINE_8, shift=4)  # Aussen-/Innenkonturen: Even-Odd
    return cv2.cvtColor(img, cv2.COLOR_GRAY2RGB), res, (0.0, 0.0)


def make_photo(tool_poly, height, tex, centre, dist=1000.0, seed=1, size=(4000, 3000), f=3200.0):
    """Synthetisches Foto: Textur (RGB, px/mm, mm-Ursprung) + Werkzeug-Prisma (Grundriss tool_poly, Hoehe height mm)."""
    rng = np.random.default_rng(seed)
    tex, s_t, (x0, y0) = tex
    K = np.array([[f, 0, size[0] / 2], [0, f, size[1] / 2], [0, 0, 1]])
    R, _ = cv2.Rodrigues(np.array([0.12, -0.08, 0.09]))
    t = np.array([0, 0, dist]) - R @ np.array([*centre, 0.0])  # Kamera blickt auf `centre`
    Hb = K @ np.c_[R[:, 0], R[:, 1], t]
    tex2board = np.array([[1 / s_t, 0, x0], [0, 1 / s_t, y0], [0, 0, 1]])
    photo = cv2.warpPerspective(tex, Hb @ tex2board, size, flags=cv2.INTER_AREA, borderValue=(255, 255, 255))
    # Werkzeug: Vereinigung der Grundrisse von z=0 bis z=-height (Kamera liegt bei negativem z) = beobachtete Silhouette.
    # 4fach ueberabgetastet, sonst blaeht fillPoly (Randpixel inklusive) die Silhouette um ~0,3 mm je Seite auf.
    base = np.array(tool_poly.exterior.coords)[:-1]
    uvs = []
    for z in np.linspace(0, height, 12 if height else 1):
        uv, _ = cv2.projectPoints(np.c_[base, -np.full(len(base), z)], cv2.Rodrigues(R)[0], t, K, None)
        uvs.append(uv.reshape(-1, 2))
    lo, hi = np.floor(np.vstack(uvs).min(0)).astype(int) - 3, np.ceil(np.vstack(uvs).max(0)).astype(int) + 3
    S = 4
    hm = np.zeros(((hi[1] - lo[1]) * S, (hi[0] - lo[0]) * S), np.uint8)
    for uv in uvs:
        cv2.fillPoly(hm, [np.round((uv - lo + 0.5) * S - 0.5).astype(np.int32)], 255)
    alpha = cv2.resize(hm, None, fx=1 / S, fy=1 / S, interpolation=cv2.INTER_AREA)[..., None] / 255.0
    sl = (slice(lo[1], hi[1]), slice(lo[0], hi[0]))
    photo[sl] = (photo[sl] * (1 - alpha) + np.array((110, 100, 95)) * alpha).astype(np.uint8)  # RGB-Grau
    gx = np.linspace(0.82, 1.0, size[0])[None, :, None] * np.linspace(0.95, 1.0, size[1])[:, None, None]
    photo = photo.astype(np.float32) * gx + rng.normal(0, 2.0, photo.shape)
    photo = cv2.GaussianBlur(np.clip(photo, 0, 255).astype(np.uint8), (0, 0), 1.0)
    return cv2.cvtColor(photo, cv2.COLOR_RGB2BGR), f / np.hypot(*size) * 43.2666


def hausdorff(a, b):
    return a.hausdorff_distance(b)


def run_case(label, tex, centre, truth, name_prefix, write, dist, tol=0.8, **kw):
    for name, h in (("flach", 0.0), ("Prisma 25 mm hoch", 25.0)):
        photo, f35 = make_photo(truth, h, tex, centre, dist)
        if write:
            cv2.imwrite(str(HERE / "beispiel" / f"{name_prefix}_{'flach' if not h else 'hoch25'}.jpg"), photo, [cv2.IMWRITE_JPEG_QUALITY, 92])
        ok, buf = cv2.imencode(".jpg", photo, [cv2.IMWRITE_JPEG_QUALITY, 90])  # wie ein echtes JPEG
        photo = cv2.imdecode(buf, cv2.IMREAD_COLOR)
        m = wk.measure(photo, hoehe=h, f35=f35, **kw)
        d = hausdorff(m.polygon, truth)
        r = list(m.polygon.minimum_rotated_rectangle.exterior.coords)
        L, B = sorted((np.hypot(*np.subtract(r[1], r[0])), np.hypot(*np.subtract(r[2], r[1]))), reverse=True)
        check(f"{label}: Rechteck 120 x 50 mm ({name}, {m.tile})", d < tol and abs(L - 120) < 1.2 and abs(B - 50) < 1.2,
              f"gemessen {L:.2f} x {B:.2f} mm, Hausdorff {d:.2f} mm, Ecken-RMS {m.rms_mm:.2f} mm, Kamerahoehe {m.cam_height:.0f} mm")
        if h:
            m0 = wk.measure(photo, hoehe=0.0, f35=f35, **kw)
            print(f"      zum Vergleich ohne Parallaxe-Korrektur: Hausdorff {hausdorff(m0.polygon, truth):.2f} mm")


def test_pipeline(write):
    # A3-Rahmenkachel: bekanntes Rechteck 120 x 50 mm, 12 Grad gedreht, nicht mittig
    cx, cy = ck.COLS * ck.SQUARE / 2 + 30, ck.ROWS * ck.SQUARE / 2 - 12
    box = lambda cx, cy: affinity.rotate(Polygon([(cx - 60, cy - 25), (cx + 60, cy - 25), (cx + 60, cy + 25), (cx - 60, cy + 25)]), 12)
    run_case("A3-Rahmen", a3_texture(), (ck.COLS * ck.SQUARE / 2, ck.ROWS * ck.SQUARE / 2), box(cx, cy), "probefoto_synthetisch_a3", write, 1000.0)
    # 3D-Module 4 x 3, Module 5 und 6 unbedruckt (Werkzeugflaeche 450 x 225 mm in der Mitte)
    run_case("Module 4x3", module_texture(4, 3, {5, 6}), (450, 337.5), box(450 + 40, 337.5 - 8), "probefoto_synthetisch_module", write, 1500.0, tol=1.0,
             raster=(4, 3), leer=(5, 6))


def _render_section(polys, side, res=10, pad=20):
    img = np.full((int(side * res) + 2 * pad, int(side * res) + 2 * pad), 255, np.uint8)
    pts = [np.round(np.c_[p[:, 0] * res + pad, (side - p[:, 1]) * res + pad]).astype(np.int32) for p in polys]
    cv2.fillPoly(img, pts, 0)  # Aussen-/Innenkonturen: Even-Odd
    return cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)


def test_modules():
    import modul_3d as m3
    from manifold3d import JoinType
    # Muster der STL-Geometrie ist als ChArUco lesbar, auch mit 0,2 mm Farbverlauf (0,4er Duese) in beide Richtungen
    for t in (0, 7, 23):
        sec, _ = m3.black_section(t)
        for bleed in (0.0, 0.2, -0.2):
            s2 = sec.offset(bleed, JoinType.Miter) if bleed else sec
            found = wk.find_tiles(_render_section(s2.to_polygons(), m3.PITCH), ck.SQUARE, ck.MODUL)
            n = len(found[t][0]) if t in found else 0
            check(f"Modul T{t}: Muster lesbar, Farbkante {bleed:+.1f} mm", set(found) == {t} and n == 49, f"Ecken {n}")
    # Keil-Key zwischen zwei Modulen (rechte Kante von A, linke von B)
    A, _ = m3.module_solids(0)
    B = m3.module_solids(1)[0].translate((m3.PITCH, 0, 0))
    rot, at = m3._edge_frames()[0]
    key = lambda dz=0.0: m3.key_placed(rot, at, 40.0, dz)
    hit = lambda k, X: (k ^ X).volume()
    check("Key: sitzt ohne Ueberschneidung", hit(key(), A) < 0.01 and hit(key(), B) < 0.01)
    check("Key: von unten einsetzbar", all(hit(key(dz), A) + hit(key(dz), B) < 0.01 for dz in (8, 4, 2, 0)))
    check("Key: Fuge oeffnet hoechstens 0,4 mm", hit(key(), B.translate((0.4, 0, 0))) > 1)
    t = math.tan(math.radians(m3.TAPER))
    g = 0.3   # Fuge 0,3 offen: Key sitzt hoeher, beim Anziehen zieht der Keil B heran
    check("Keil: bei 0,3 mm Fuge sitzt der Key hoeher und zieht beim Anziehen zu",
          hit(key(g / (2 * t) + 0.25), B.translate((g, 0, 0))) < 0.01 and hit(key(), B.translate((g, 0, 0))) > 1)
    check("Keil: Key setzt nicht am Taschenboden auf, Fluegelende drueckt nicht auseinander, Key unter der Oberflaeche",
          m3.H - m3.POCKET_D <= m3.KEY_Z - m3.TRAVEL + 1e-9 and m3.END_GAP >= 3 * m3.TRAVEL * t
          and m3.KEY_Z + m3.KEY_T <= m3.H - 0.2)
    check("Key: Seitenversatz hoechstens 0,2 mm (Ziel < 0,3)", hit(key(), B.translate((0, 0.2, 0))) > 1)
    w, b = m3.module_solids(0)
    d = 0.1   # 0,1 unter der Oberflaeche: Modulkante 0,3 in der Fase
    top = (w + b).slice(m3.H - d)
    face = m3.outline().offset(d - m3.CHAMFER, JoinType.Round)
    check("Modul: Musterseite geschlossen (Taschen nur unten), Kante gefast", abs(top.area() - face.area()) < 5,
          f"{top.area():.0f} von {face.area():.0f} mm2")
    pockets = sum((m3.pocket_top_cs(d).rotate(rot).translate(at(s)) ^ m3.outline()).area()
                  for rot, at in m3._edge_frames() for s in m3.KEY_POS)
    check("Modul: Key-Taschen unten offen", ((w.slice(d) ^ m3.CrossSection.batch_boolean(
        [m3.pocket_top_cs(d).rotate(rot).translate(at(s)) for rot, at in m3._edge_frames() for s in m3.KEY_POS], m3.OpType.Add)).area()
        < 1e-3 and pockets > 100))
    key0 = m3.key_solid()
    check("Key: Unterkante 45 Grad gefast (keine Stufe)",
          all(abs(lo - (hi - m3.CHAMFER)) < 0.05 for lo, hi in zip(key0.slice(0.01).bounds()[2:], key0.slice(m3.CHAMFER + 0.01).bounds()[2:])))
    # Anschraub-Muttern: gleiche Pause, Loch von unten offen, endet unter dem Muster
    sl = lambda z: w.slice(z)
    hx = [m3._poly([(mx + m3.NUT_AF / math.sqrt(3) * math.cos(math.radians(30 + 60 * j)),
                     my + m3.NUT_AF / math.sqrt(3) * math.sin(math.radians(30 + 60 * j))) for j in range(6)]) for mx, my in m3.MOUNT_XY]
    zc = m3.H - (m3.NUT_BOTTOM + m3.NUT_TOP) / 2   # Gebrauchslage
    dot = lambda xy, r: m3.CrossSection.circle(r, 24).translate(xy)
    check("Anschraub-Muttern: Tasche auf Pausenhoehe, Mutter passt (Wand >= 6 Linien), Loch von unten offen, oben >= 2 mm zu",
          all((h ^ sl(zc)).area() < 1e-3 and (h.offset(3.6, JoinType.Round) - h.offset(0.2, JoinType.Miter) - sl(zc)).area() < 1e-2
              for h in hx)
          and all((dot(xy, 1.5) ^ sl(0.5)).area() < 1e-3 and (dot(xy, 1.5) - sl(m3.MOUNT_HOLE_TOP + 0.5)).area() < 1e-3
                  for xy in m3.MOUNT_XY) and m3.H - m3.MOUNT_HOLE_TOP >= 2.0)
    fl = m3.H - m3.SKIN   # Zellendecke, Gebrauchslage
    check("Anschraub-Loecher: Eingang 45 Grad gefast",
          all((dot(xy, m3.CLEAR_D / 2 + m3.HOLE_CHAMFER - 0.1) ^ sl(0.05)).area() < 1e-2
              and (dot(xy, m3.CLEAR_D / 2 + 0.15) ^ sl(m3.HOLE_CHAMFER + 0.1)).area() > 1.0 for xy in m3.MOUNT_XY))
    rib_x = m3.RIB_PITCH + m3.RIB / 2   # rechte Flanke der ersten Rippe, Zellmitte in y
    probe = lambda dx, z: (m3.CrossSection.square((0.2, 0.2)).translate((rib_x + dx - 0.1, 37.5)) ^ sl(z)).area()
    check("Fase Rippe -> Deckhaut: 45 Grad, Boden frei dahinter",
          probe(1.5, fl - 0.3) > 0.03 and probe(1.0, fl - 1.5) < 1e-3
          and probe(m3.FLOOR_CHAMFER + 0.3, fl - 0.05) < 1e-3)
    # Ecke Key-Tasche / Modulkante an der Fuge verrundet, Keilflanken unveraendert (Key-Koordinaten, halbe Taschentiefe)
    zm = (m3.KEY_T + m3.RECESS) / 2
    old = m3._pocket().slice(zm)
    new = (m3._pocket() + m3._pocket_edge_round()).slice(zm)
    yc = (old ^ m3.CrossSection.square((0.01, 40.0)).translate((m3.GAP / 2, -20.0))).bounds()[3]
    corner = lambda sy: m3.CrossSection.square((0.1, 0.1)).translate((m3.GAP / 2 + 0.1, sy * (yc + 0.1) - (0.1 if sy < 0 else 0)))
    far = m3.CrossSection.square((40.0, 40.0)).translate((m3.GAP / 2 + m3.R_EDGE + 0.5, -20.0))
    check("Key-Tasche: Ecken an der Modulkante verrundet, Flanken unveraendert",
          all((corner(sy) - new).area() < 1e-4 and (corner(sy) ^ old).area() < 1e-4 for sy in (1, -1))
          and ((new ^ far) - old.offset(0.01, JoinType.Round)).area() < 1e-3, f"Ecke bei y = +-{yc:.2f}")
    pa, pb = m3.probe_solids()
    check("Probestueck: Key sitzt ohne Ueberschneidung, Muttertaschen drin",
          hit(key(), pa) < 0.01 and hit(key(), pb) < 0.01 and hit(key(), pb.translate((0.4, 0, 0))) > 1
          and all(len(p.slice(zc).to_polygons()) == 2 for p in (pa, pb)))
    # Mutter M3 in der Druckpause (Druck-z = Kopf-Rahmen-z): bei 0,2er und 0,3er Schichten liegt die Mutter beim
    # Pausieren schon ganz in der offenen Tasche, und die Schicht danach ist noch Tasche (Bruecke erst danach)
    ok = []
    for lh in (0.2, 0.3):
        t = lh + lh * math.floor((m3.PAUSE_Z - lh) / lh + 1e-6)   # letzte Schicht vor der Pause
        ok.append(t - m3.NUT_BOTTOM >= m3.NUT_H + 0.1 and t + lh <= m3.NUT_TOP + 1e-6)
    check("Mutter: Pause bei 0,2 und 0,3 mm Schicht eine Schicht vor der Bruecke, Mutter versenkt", all(ok),
          f"--pause {m3.PAUSE_Z:.1f}")
    rot, at = m3._edge_frames()[0]
    x, y = at(40.0)
    hx = x + m3.SCREW_X * math.cos(math.radians(rot))
    pocket = w.slice(zc)
    nut = m3._poly([(hx + m3.NUT_AF / math.sqrt(3) * math.cos(math.radians(30 + 60 * j)),
                     y + m3.NUT_AF / math.sqrt(3) * math.sin(math.radians(30 + 60 * j))) for j in range(6)])
    check("Mutter: passt in die verrundete Tasche, rundum >= 1,2 mm Material",
          (nut ^ pocket).area() < 1e-3 and ((ring := nut.offset(1.35, JoinType.Miter) - nut.offset(0.2, JoinType.Miter)) - pocket).area() < 1e-2)
    check("Mutter: >= 1,6 mm Material zwischen Key-Tasche und Mutter", m3.NUT_ROOF >= 1.6)
    check("Schraube M3x8: angezogen ganz durch die Mutter, vor dem Anziehen >= 1,5 mm Eingriff, Loch endet im Material",
          m3.SCREW_TIP <= m3.NUT_TOP - m3.NUT_H and m3.NUT_TOP - (m3.SCREW_TIP + m3.TRAVEL) >= 1.5
          and m3.SCREW_TIP - 1.0 >= 2.0, f"Spitze z {m3.SCREW_TIP:.1f}")
    # Beschriftung Unterseite: in Drucklage von oben lesbar (nicht gespiegelt), in der Mittelzelle, druckbar
    for tile in (7, None):
        wt, ink = m3.module_solids(tile)
        lab = m3.label_cs(tile)
        cell = m3.CrossSection.batch_boolean([m3.CrossSection.square((m3.RIB_PITCH - m3.RIB - 2, m3.RIB_PITCH - m3.WALL - m3.RIB / 2 - 2))
                                              .translate((m3.RIB_PITCH + m3.RIB / 2 + 1, k * m3.RIB_PITCH + (m3.RIB / 2 if k else m3.WALL) + 1))
                                              for k in range(3)], m3.OpType.Add) - m3.CrossSection.batch_boolean(
            [m3.CrossSection.circle(m3.MOUNT_D / 2 + 1, 24).translate((x, m3.PITCH - y)) for x, y in m3.MOUNT_XY], m3.OpType.Add)
        zl = m3.SKIN - m3.LABEL_H / 2   # Drucklage: oberste Schichten der Deckhaut
        printed = m3.to_print(ink).slice(zl) ^ cell
        check(f"Beschriftung {tile}: schwarz, flaechenbuendig, in Drucklage lesbar, in den Zellen der Mittelspalte",
              (printed - lab).area() + (lab - printed).area() < 1.0 and abs((lab ^ cell).area() - lab.area()) < 1e-3
              and (m3.to_print(wt).slice(zl) ^ lab).area() < 1e-2 and m3.to_print(wt + ink).slice(m3.SKIN + 0.05).area()
              < m3.to_print(wt).slice(m3.SKIN - 0.05).area()
              and (m3.to_print(wt).slice(m3.SKIN + 0.05) ^ lab).area() < 1e-2)   # Hohlkehle verdeckt keine Schrift
        closed = lab.offset(0.3, JoinType.Round).offset(-0.3, JoinType.Round)
        opened = lab.offset(-0.4, JoinType.Round).offset(0.4, JoinType.Round)
        signed = lambda q: 0.5 * np.sum(q[:, 0] * np.roll(q[:, 1], -1) - np.roll(q[:, 0], -1) * q[:, 1])
        holes = [m3._poly(q[::-1]) for q in lab.to_polygons() if signed(q) < 0]
        shut = sum((h - closed).area() < 0.05 for h in holes)
        check(f"Beschriftung {tile}: Punzen >= 0,6 mm offen, Striche >= 0,8 mm", shut == 0 and opened.area() > 0.9 * lab.area(),
              f"{len(holes)} Punzen, {shut} zu, Strichflaeche {opened.area() / lab.area():.0%}")


if __name__ == "__main__":
    test_pdfs()
    test_modules()
    test_pipeline("--foto-schreiben" in sys.argv)
    print("\nALLES OK" if not fails else f"\n{len(fails)} FEHLER: {fails}")
    sys.exit(1 if fails else 0)
