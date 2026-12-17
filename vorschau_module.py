#!/usr/bin/env python
"""Uebersichtsbild der 3D-Module -> beispiel/module_vorschau.png (Tischraster, Unterseite, Key, Schnitt)."""
import sys
from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import PathPatch, Rectangle
from matplotlib.path import Path as MPath

import modul_3d as m

P = m.PITCH


def patch(polys, off=(0, 0), **kw):
    v, c = [], []
    for p in polys:
        p = np.asarray(p) + off
        v += list(p) + [p[0]]
        c += [MPath.MOVETO] + [MPath.LINETO] * (len(p) - 1) + [MPath.CLOSEPOLY]
    return PathPatch(MPath(v, c), **kw)


def main(cols=6, rows=4, table=(1264, 900)):
    fig = plt.figure(figsize=(16, 10))
    ax = fig.add_axes([0.02, 0.38, 0.56, 0.58]); ax.set_aspect("equal"); ax.axis("off")
    for t in range(cols * rows):
        c, r = t % cols, t // cols
        ox, oy = c * P, (rows - 1 - r) * P
        sec, outl = m.black_section(t)
        ax.add_patch(patch(outl.to_polygons(), (ox, oy), fc="#f4f1ea", ec="#999", lw=0.5))
        ax.add_patch(patch(sec.to_polygons(), (ox, oy), fc="#222", ec="none"))
        ax.text(ox + P / 2, oy + P / 2, f"T{t}", ha="center", va="center", fontsize=13, color="#e65100", weight="bold",
                bbox=dict(fc="white", ec="none", alpha=0.8, pad=1))
    key = m.key_solid().slice(m.KEY_T - 0.01)
    for c in range(cols):
        for r in range(rows):
            ox, oy = c * P, (rows - 1 - r) * P
            for s in m.KEY_POS:
                if c < cols - 1:
                    ax.add_patch(patch(key.translate((ox + P, oy + s)).to_polygons(), fc="#1e88e5", ec="none"))
                if r < rows - 1:
                    ax.add_patch(patch(key.rotate(90).translate((ox + s, oy)).to_polygons(), fc="#1e88e5", ec="none"))
    tx = (cols * P - table[0]) / 2
    ax.add_patch(Rectangle((tx, 0), *table, fill=False, ec="#d32f2f", lw=2, ls="--"))
    ax.text(tx + 5, table[1] + 5, f"Tischplatte laut Rhino-Datei {table[0]} x {table[1]} mm (rot, vor Ort nicht gemessen)",
            color="#d32f2f", fontsize=9, va="bottom")
    ax.set_xlim(-10, cols * P + 10); ax.set_ylim(-10, rows * P + 40)
    ax.set_title(f"Zielgeometrie: {cols} x {rows} Module = {cols * P:.0f} x {rows * P:.0f} mm, {cols * rows} Module, "
                 f"{m.key_count(cols, rows)} Keys (blau, liegen unten)", fontsize=12)
    wp = m.to_print(m.module_solids(7)[0])    # Drucklage von oben = Unterseite, Schrift lesbar
    a2 = fig.add_axes([0.62, 0.42, 0.36, 0.53]); a2.set_aspect("equal"); a2.axis("off")
    a2.add_patch(patch(wp.slice((m.NUT_BOTTOM + m.NUT_TOP) / 2).to_polygons(), fc="#cfd8dc", ec="#37474f", lw=0.6))
    a2.add_patch(patch(m.label_cs(7).to_polygons(), fc="#111", ec="none"))
    a2.set_xlim(-5, P + 5); a2.set_ylim(-5, P + 5)
    a2.set_title("Unterseite T07 (= Drucklage von oben): Rippen, Bloecke mit Muttertaschen M3, 2 Muttern zum Anschrauben,\n"
                 "Logo + Name schwarz eingelegt. 225 x 225 x 15 mm, Ecken R3, Zellen R2, ca. 240 g PLA", fontsize=9)
    A, _ = m.module_solids(0)
    B = m.module_solids(1)[0].translate((P, 0, 0))
    rot, at = m._edge_frames()[0]
    k = m.key_placed(rot, at, 40.0)
    a3 = fig.add_axes([0.04, 0.02, 0.26, 0.28]); a3.set_aspect("equal"); a3.axis("off")
    for X in (A, B):
        a3.add_patch(patch(X.slice(1.0).to_polygons(), fc="#eceff1", ec="#37474f", lw=0.7))
    a3.add_patch(patch(k.slice(1.0).to_polygons(), fc="#1e88e5", ec="#0d47a1", lw=0.7))
    a3.set_xlim(P - 20, P + 20); a3.set_ylim(40 - 16, 40 + 16)
    a3.set_title(f"Key von unten gesehen, Ecken R{m.R_KEY:g}, alle Taschen gleich", fontsize=9)
    a4 = fig.add_axes([0.34, 0.02, 0.32, 0.28]); a4.set_aspect("equal"); a4.axis("off")
    cut = lambda X: X.rotate((-90, 0, 0)).slice(-40.001)
    for X in (A, B):
        a4.add_patch(patch(cut(X).to_polygons(), fc="#eceff1", ec="#37474f", lw=0.7))
    a4.add_patch(patch(cut(k).to_polygons(), fc="#1e88e5", ec="#0d47a1", lw=0.7))
    a4.set_xlim(P - 30, P + 30); a4.set_ylim(-1, m.H + 1)
    a4.set_title(f"Schnitt: Keil {m.TAPER:g} Grad, {m.RECESS:g} mm hinter der Unterseite, {m.TRAVEL:g} mm Luft dahinter;\n"
                 "Anziehen zieht die Module zusammen. Darueber Mutter M3, beim Druck eingelegt", fontsize=9)
    fig.text(0.70, 0.08, "Aufbau, Muster nach unten:\n1. Module auf den ebenen Tisch legen\n"
             "2. zusammenschieben, Keys von oben (= Unterseite) einlegen\n3. je Key 2 x M3x8 anziehen: der Keil zieht die Fuge zu\n"
             "4. Raster umdrehen. Loesen: Schrauben raus, Key raushebeln.\nAlle Module gleich, nur das Muster (IDs) unterscheidet sie.",
             fontsize=10, va="bottom")
    out = Path(__file__).parent / "beispiel" / "module_vorschau.png"
    fig.savefig(out, dpi=105)
    print(out)


if __name__ == "__main__":
    main()
