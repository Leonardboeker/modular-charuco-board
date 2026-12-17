#!/usr/bin/env python
"""ChArUco-Kacheln im A3-Format (420 x 297 mm quer), jede Kachel mit eigenem ID-Bereich.

Jede Kachel ist ein eigenstaendiges ChArUco-Board (16 x 11 Quadrate, 25 mm, Marker 18 mm,
DICT_5X5_1000). Kachel t nutzt die Marker-IDs t*88 ... t*88+87. Dadurch erkennt die Software
aus den IDs, welche Kachel sie sieht, und rechnet die Pose je Kachel. Die Kacheln muessen
nicht exakt aneinanderstossen.

Zwei Modi, gleiche IDs/Geometrie:
  voll    Alle Quadrate bedruckt (Tisch, Kamerakalibrierung).
  rahmen  Nur ein Ring von 2 Quadraten, die Mitte (300 x 175 mm) bleibt weiss. Dort liegt das Werkzeug.

Aufruf:  python charuco_kacheln.py [--ausgabe pdf] [--spalten 3 --zeilen 3]
"""
import argparse
from pathlib import Path

import cv2
import numpy as np
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas

DICT_NAME = "DICT_5X5_1000"
DICT_ID = cv2.aruco.DICT_5X5_1000
SQUARE = 25.0            # mm
MARKER = 18.0            # mm
COLS, ROWS = 16, 11      # A3-Kachel: Quadrate je Kachel -> 400 x 275 mm auf 420 x 297 mm
RING = 2                 # Ringbreite im Modus "rahmen" (min. 2, sonst gibt es keine Ecken)
PAGE_W, PAGE_H = 420.0, 297.0
N_MARKERS = COLS * ROWS // 2          # 88 je A3-Kachel
MAX_TILES = 1000 // N_MARKERS         # 11, Grenze des Dictionaries


class Profil:
    """Raster einer Kachel: Quadrate je Seite, Markeranzahl und ID-Budget."""
    def __init__(self, name, cols, rows):
        self.name, self.cols, self.rows = name, cols, rows
        self.n_markers = cols * rows // 2
        self.max_tiles = 1000 // self.n_markers


A3 = Profil("A3", COLS, ROWS)
MODUL = Profil("modul", 8, 8)   # 3D-Modul: Muster 200 mm auf 225-mm-Raster, 32 Marker, bis 31 Module
MODUL_PITCH = 225.0             # Rastermass der Module; Muster sitzt mittig mit 12,5 mm Rand


def dictionary():
    return cv2.aruco.getPredefinedDictionary(DICT_ID)


def make_board(tile, square=SQUARE, prof=A3):
    """CharucoBoard fuer Kachel `tile`. Einheit mm, Ursprung links oben, x rechts, y unten."""
    if not 0 <= tile < prof.max_tiles:
        raise ValueError(f"Kachel {tile}: erlaubt sind 0..{prof.max_tiles - 1}")
    n = prof.n_markers
    ids = np.arange(tile * n, (tile + 1) * n, dtype=np.int32).reshape(-1, 1)
    return cv2.aruco.CharucoBoard((prof.cols, prof.rows), square, square * MARKER / SQUARE, dictionary(), ids)


def is_blank(c, r):
    """True fuer Quadrate in der freien Mitte (Modus rahmen)."""
    return RING <= c < COLS - RING and RING <= r < ROWS - RING


def blank_rect(square=SQUARE):
    """Freie Mitte (x0, y0, x1, y1) in Board-mm."""
    return (RING * square, RING * square, (COLS - RING) * square, (ROWS - RING) * square)


def black_groups(tile, mode="voll", square=SQUARE, prof=A3):
    """Schwarze Flaechen einer Kachel als Gruppen von Rechtecken (x, y, w, h) in Board-mm, y nach unten.
    Eine Gruppe = ein schwarzes Quadrat oder die schwarzen Zellen eines Markers."""
    board = make_board(tile, square, prof)
    groups = []
    blank = (lambda c, r: is_blank(c, r)) if mode == "rahmen" else (lambda c, r: False)
    for r in range(prof.rows):
        for col in range(prof.cols):
            if (col + r) % 2 == 0 and not blank(col, r):  # schwarzes Quadrat (Marker sitzen auf den weissen)
                groups.append([(col * square, r * square, square, square)])
    n = dictionary().markerSize + 2
    cell = square * MARKER / SQUARE / n
    for obj, mid in zip(board.getObjPoints(), board.getIds().ravel()):
        mx, my = float(obj[0][0]), float(obj[0][1])
        if blank(int(mx // square), int(my // square)):
            continue
        bits = cv2.aruco.generateImageMarker(dictionary(), int(mid), n)
        g = []
        for j, row in enumerate(bits):
            i = 0
            while i < n:  # zusammenhaengende schwarze Zellen einer Zeile als ein Rechteck
                if row[i] == 0:
                    k = i
                    while k < n and row[k] == 0:
                        k += 1
                    g.append((mx + i * cell, my + j * cell, (k - i) * cell, cell))
                    i = k
                else:
                    i += 1
        groups.append(g)
    return groups


def draw_tile(c, tile, mode, cols_per_row, square=SQUARE):
    ox, oy = (PAGE_W - COLS * square) / 2, (PAGE_H - ROWS * square) / 2
    c.setFillGray(0)
    for g in black_groups(tile, mode, square):
        p = c.beginPath()
        for x, y, w, h in g:
            p.rect((ox + x) * mm, (PAGE_H - oy - y - h) * mm, w * mm, h * mm)
        c.drawPath(p, stroke=0, fill=1)
    # Beschriftung nur im weissen Rand, nie im Board
    zl, sp = divmod(tile, cols_per_row)
    c.setFont("Helvetica", 6.5)
    lo, hi = tile * N_MARKERS, (tile + 1) * N_MARKERS - 1
    c.drawString(ox * mm, (PAGE_H - 6) * mm,
                 f"ChArUco-Kachel T{tile}  (Zeile {zl + 1}, Spalte {sp + 1})  |  {mode}  |  IDs {lo}-{hi}  |  "
                 f"{DICT_NAME}  |  Quadrat {square:g} mm, Marker {square * MARKER / SQUARE:g} mm  |  "
                 f"Druck 100 %, nicht anpassen")
    y0 = 5.5 * mm
    c.setLineWidth(0.3)
    c.setStrokeGray(0)
    c.line(ox * mm, y0, (ox + 100) * mm, y0)
    for k in range(0, 101, 10):
        c.line((ox + k) * mm, y0 - (1.6 if k % 50 == 0 else 1.0) * mm, (ox + k) * mm, y0 + (1.6 if k % 50 == 0 else 1.0) * mm)
    c.drawString((ox + 103) * mm, y0 - 1 * mm, "= 100 mm. Nach dem Druck nachmessen; weicht es ab, Skript mit --quadrat <gemessen> nutzen")
    c.showPage()


def write_pdf(path, tiles, mode, cols_per_row, square=SQUARE):
    c = canvas.Canvas(str(path), pagesize=(PAGE_W * mm, PAGE_H * mm))
    c.setTitle(f"ChArUco A3 {mode}")
    for t in tiles:
        draw_tile(c, t, mode, cols_per_row, square)
    c.save()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ausgabe", default=str(Path(__file__).parent / "pdf"))
    ap.add_argument("--spalten", type=int, default=3, help="Kacheln je Zeile (nur fuer die Beschriftung)")
    ap.add_argument("--zeilen", type=int, default=3)
    a = ap.parse_args()
    n = a.spalten * a.zeilen
    if n > MAX_TILES:
        raise SystemExit(f"{n} Kacheln, das Dictionary reicht nur fuer {MAX_TILES}")
    out = Path(a.ausgabe)
    out.mkdir(parents=True, exist_ok=True)
    for mode in ("rahmen", "voll"):
        p = out / f"charuco_A3_{mode}_T0-T{n - 1}.pdf"
        write_pdf(p, range(n), mode, a.spalten)
        print(p)


if __name__ == "__main__":
    main()
