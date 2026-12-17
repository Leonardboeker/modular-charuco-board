#!/usr/bin/env python
"""3D-druckbare ChArUco-Module (Raster 225 mm) mit Schmetterlings-Keys an den Seiten -> STL.

Modul (Gebrauchslage, Muster oben):
  - 224,7 x 224,7 x 15 mm, Ecken R3, unten verrippt (Rand 3 mm, Rippen alle 75 mm, Zellen R2), Deckhaut 2,4 mm.
  - ChArUco 8 x 8 Quadrate a 25 mm (200 mm) mittig, 12,5 mm weisser Rand. Muster 0,6 mm tief als schwarze
    Einlage (*_weiss.stl + *_schwarz.stl, gleiche Koordinaten). Modul t hat die IDs t*32 .. t*32+31.
  - Je Kante 2 Taschen fuer Schmetterlings-Keys, 40 mm von den Ecken, von UNTEN offen, alle gleich; die
    Musterseite bleibt geschlossen. Keil: Flanken 15 Grad schraeg (an der Unterseite breiter); beim Anziehen der
    Schrauben (von unten) wandert der Key tiefer in die Tasche und zieht die Module an der Kante zusammen.
    Alle Module sind gleich (bis auf das Muster) und beliebig tauschbar.
  - Ueber jeder Taschenhaelfte eine eingeschlossene Mutter M3 (ISO 4032), dazu 2 Muttern auf den Rippen neben der
    Modulnummer zum Anschrauben von unten; alle auf gleicher Hoehe, beim Druck in einer Pause eingelegt.
  - 45-Grad-Fase 0,4 mm an der Musterkante (liegt im Druck am Bett), am Taschenrand und an der Key-Schmalseite.
  - Unterseite, mittlere Zellspalte: Logo | Modulnummer | Name + ID-Bereich, schwarz und flaechenbuendig eingelegt.
Key (PETG): Doppel-Schwalbenschwanz 5,8 mm dick, breit 10 mm Hals, Fluegel 10 mm, Flanken 30 Grad im Grundriss
  und 15 Grad Keil, Ecken R1,5, sitzt 0,4 mm hinter der Unterseite, je Fluegel eine Senkung fuer M3x8 (ISO 4762).
STL-Ausgabe in Drucklage: Module mit dem Muster nach unten (flach, matt auf Texturplatte, kein Verzug durch
Rippen am Bett), Keys flach.

    python modul_3d.py --raster 6x4            # Module T0..T23, unbedrucktes Modul, Key -> stl/
    python modul_3d.py --module 0,5 --key
"""
import argparse
import functools
import math
import re
from pathlib import Path

import numpy as np
from manifold3d import CrossSection, FillRule, JoinType, Manifold, OpType
from matplotlib.font_manager import FontProperties
from matplotlib.textpath import TextPath

import charuco_kacheln as ck

SQUARE = ck.SQUARE
PITCH = ck.MODUL_PITCH              # Rastermass 225
PAT = ck.MODUL.cols * SQUARE        # 200 mm Muster
OFF = (PITCH - PAT) / 2             # 12,5 mm Rand
GAP = 0.1                           # Modul 0,05 je Seite kleiner; der Keil zieht die Module an der Kante zusammen
H = 15.0                            # Modulhoehe
SKIN = 2.4                          # Deckhaut oben
DEPTH = 0.6                         # schwarze Einlage
WALL, RIB, RIB_PITCH = 3.0, 2.0, 75.0
# Key (Eigene Startwerte aus dem Recherchebericht, vor Serie per Coupon pruefen)
NECK, WING, ANGLE = 10.0, 10.0, 30.0
KEY_T = 5.8
# Keil (Leo 06.12.2026): Flanken oben breiter, beim Anziehen rutscht der Key tiefer und zieht beide Module zur Fuge.
# Je mm Weg nach unten schliesst sich die Fuge um 2 * tan(TAPER) je Seite (Schwalbenschwanz 30 Grad halbiert den Weg).
TAPER = 15.0                        # Flankenneigung gegen die Senkrechte
RECESS = 0.4                        # Key-Oberkante unter der Oberflaeche, wenn die Module anliegen
TRAVEL = 0.8                        # Luft unter dem Key: zieht bis 2 * 0,8 * tan 15 = 0,43 mm Fuge zu
FIT = 0.05                          # Spiel je Flanke; ein Druck mit +0,1 Uebermass hebt den Key um 0,4 mm
END_GAP = 0.8                       # Fluegelende: muss 3 * TRAVEL * tan(TAPER) schlucken, sonst drueckt es auseinander
POCKET_D = RECESS + KEY_T + TRAVEL  # 7,0
KEY_POS = (40.0, PITCH - 40.0)      # Key-Mitten entlang jeder Kante
CHAMFER = 0.4                       # 45-Grad-Fase an allen Kanten, die im Druck am Bett liegen (gegen Elefantenfuss)
SCREW_X = 5.5                       # Schraube je Fluegel, Abstand zur Fuge
CB_D, CB_DEPTH, CLEAR_D, SCREW_L = 6.5, 3.2, 3.4, 8.0   # M3x8 ISO 4762, Senkung im Key
# Mutter M3 ISO 4032 (SW 5,5, Hoehe 2,4) eingeschlossen; Tasche nach _standards/3d-druck/SCHRAUBLOECHER.md
# (+0,3 auf SW), Tiefe 3,2: Raum fuer die Mutter (2,4) plus eine Schicht Luft bis zur Pause (s. PAUSE_Z).
NUT_AF, NUT_H = 5.5, 2.4
NUT_POCKET_AF, NUT_POCKET_D, R_NUT = 5.8, 3.2, 0.4
NUT_ROOF = 2.0                      # Material zwischen Key-Taschenboden und Mutter (traegt die Schraubkraft)
# Keys, Taschen und Muttern werden in einem "Kopf-Rahmen" gebaut (Tasche offen bei z=H) und dann mit flip() auf die
# Unterseite gespiegelt (Leo 06.12.2026: Musterseite bleibt geschlossen). Kopf-Rahmen-z = Druck-z.
NUT_TOP = H - POCKET_D - NUT_ROOF   # Kopf-Rahmen/Drucklage: Oberkante Muttertasche (6,0), darueber die Bruecke
NUT_BOTTOM = NUT_TOP - NUT_POCKET_D # 2,8
# Pause eine Schicht vor der Bruecke: Mutter (2,4) liegt dann schon ganz in der offenen Tasche, die naechste Schicht
# druckt nur Waende um sie herum. Bei 0,2er und 0,3er Schichten gleich, auch wenn Orca eine Schicht anders zaehlt.
PAUSE_Z = NUT_TOP - 0.4             # 5,6: orca_slice.py --pause 5.6
SCREW_TIP = H - RECESS - CB_DEPTH - SCREW_L  # 3,4 (Kopf-Rahmen): Key angezogen, Spitze hinter der Mutter = voller Eingriff
# Zwei Muttern zum Anschrauben von unten (Leo 06.12.2026): auf den Rippen links und rechts der Modulnummer, gleiche
# Hoehe wie die Key-Muttern (eine Pause). Schraube von unten durch 9 mm Sockel, Loch endet 2,4 mm unter dem Muster.
MOUNT_XY = ((RIB_PITCH, PITCH / 2), (2 * RIB_PITCH, PITCH / 2))
MOUNT_D = 14.0                      # Sockel um die Muttertasche: 3,65 mm Wand = 6 Linien der 0,6er Duese
MOUNT_HOLE_TOP = H - (SCREW_TIP - 1.0)  # Gebrauchslage 12,6
# Unterseite: Logo, Nummer, Name in der mittleren Zellspalte, erhaben (in Drucklage oben, liest sich von unten richtig)
NAME = "ChArUco-Raster"
LABEL_H = 0.6
FONT = FontProperties(family="Arial", weight="bold")   # Inter schloss beim Vakuum-Pod die Punzen
# Logo aus #1_Website/CI/LOGO.svg (SVG-Einheiten, y nach unten)
LOGO_D = [
    "M68.02772,398.83734 L351.49228,398.83734 L351.49228,439.33228 L68.02772,439.33228 z",
    "M247.83994,236.8586 A38.081226,38.081226 0 0 0 209.76,274.93854 L209.76,277.35355 L290.74988,277.35287 "
    "L290.74988,236.8581 z",
    "M68.02821,329.74097 L68.02797,317.848 L68.02772,155.8677 L108.52266,155.8677 L108.52266,317.848 L149.0176,317.84848 "
    "L149.0176,155.8677 L351.49228,155.8677 L351.49228,236.85759 L310.99734,236.8581 L310.99734,196.36266 "
    "L189.51253,196.36266 L189.51253,317.84747 L310.99734,317.84848 L310.99734,277.35287 L351.49228,277.3525 "
    "L351.49228,358.3424 L96.63068,358.3434 A28.601463,28.601463 0 0 1 68.02821,329.74094",
]
SEG = 48
# Verrundung (harte Regel fuer Druckteile: spitze Ecken loesen sich vom Bett und brechen). Nur das ChArUco-Muster
# bleibt scharfkantig, weil die Kamera genau diese Ecken misst.
R_KEY = 1.5                         # Key-Aussen- und Innenecken, Taschen folgen derselben Kontur
R_MODULE = 3.0                      # Modul-Aussenecken
R_CELL = 2.0                        # Innenecken der Rippenzellen
FLOOR_CHAMFER = 2.0                 # 45-Grad-Fase Rippe/Sockel/Rand -> Deckhaut (Leo 06.12.2026); im Druck oben schmaler, druckbar
R_EDGE = 1.0                        # Ecke Key-Tasche / Modulkante an der Fuge (Leo 06.12.2026: "ganz leicht")
HOLE_CHAMFER = 0.6                  # Fase am Eingang der Anschraub-Loecher: Schraube rutscht von selbst hinein


def _poly(pts):
    return CrossSection([np.asarray(pts, float)], FillRule.NonZero)


def _rect(x, y, w, h):
    return np.array([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], float)


def fillet(cs, r_out, r_in):
    """Aussenecken mit r_out, Innenecken mit r_in verrunden (Oeffnen, dann Schliessen)."""
    if r_out:
        cs = cs.offset(-r_out, JoinType.Miter).offset(r_out, JoinType.Round, 2.0, SEG)
    if r_in:
        cs = cs.offset(r_in, JoinType.Round, 2.0, SEG).offset(-r_in, JoinType.Round, 2.0, SEG)
    return cs


def wing_profile(length=WING):
    """Ein Schwalbenschwanz-Fluegel von der Fuge (x=0) nach +x, symmetrisch um y=0 (noch scharfkantig)."""
    t = math.tan(math.radians(ANGLE))
    hw0, hw1 = NECK / 2, NECK / 2 + length * t
    return _poly([(-0.01, -hw0), (length, -hw1), (length, hw1), (-0.01, hw0)])


def wedge(length, z0, z1, grow=0.0):
    """Keilkoerper z0..z1 in Key-Koordinaten (Key-Unterkante z=0, Oberkante KEY_T), Flanken um TAPER geneigt.
    Bei z=KEY_T scharfer Key-Umriss; Aussenecken R_KEY an der Key-Unterkante, Innenecken (Hals) R_KEY an der
    Oberkante. Key und Tasche liegen so auf derselben Kegelflaeche; grow = Spiel."""
    t = math.tan(math.radians(TAPER))
    w = wing_profile(length)
    shrink = (KEY_T - z0) * t
    base = fillet((w + w.mirror((1, 0))).offset(-shrink, JoinType.Miter), R_KEY + z0 * t, R_KEY + shrink)
    if grow:
        base = base.offset(grow, JoinType.Round, 2.0, SEG)
    cone = Manifold.cylinder(z1 - z0, 0.0, (z1 - z0) * t, SEG)
    return Manifold.extrude(base, 1e-3).minkowski_sum(cone).translate((0, 0, z0))


def logo_cs(height):
    """Logo als CrossSection, y nach oben, links unten auf (0,0), `height` mm hoch. Kann nur M, L, A, z."""
    polys = []
    for d in LOGO_D:
        tok, pts, i = re.findall(r"[MLAz]|-?[\d.]+", d), [], 0
        while i < len(tok):
            c = tok[i]
            if c in "ML":
                pts.append(np.array([float(tok[i + 1]), float(tok[i + 2])])); i += 3
            elif c == "A":
                r, large, sweep = float(tok[i + 1]), tok[i + 4] == "1", tok[i + 5] == "1"
                p1, p2 = pts[-1], np.array([float(tok[i + 6]), float(tok[i + 7])]); i += 8
                h = (p1 - p2) / 2
                k = math.sqrt(max(r * r - h @ h, 0.0) / (h @ h)) * (1 if large != sweep else -1)
                cen = k * np.array([h[1], -h[0]]) + (p1 + p2) / 2      # SVG-Kreisbogen, Endpunkt -> Mittelpunkt
                t1, t2 = (math.atan2(*(p - cen)[::-1]) for p in (p1, p2))
                dt = t2 - t1
                dt += 2 * math.pi if sweep and dt < 0 else -2 * math.pi if not sweep and dt > 0 else 0
                pts += [cen + r * np.array([math.cos(t1 + dt * j / 24), math.sin(t1 + dt * j / 24)]) for j in range(1, 25)]
            else:
                i += 1
        polys.append(np.array(pts) * (1, -1))
    cs = CrossSection(polys, FillRule.NonZero)
    x0, y0, x1, y1 = _bounds(cs)
    f = height / (y1 - y0)
    return cs.translate((-x0, -y0)).scale((f, f))


def _bounds(cs):
    v = np.vstack(cs.to_polygons())
    return (*v.min(0), *v.max(0))


def text_cs(s, cap):
    """Text in Arial Bold, Versalhoehe `cap` mm, links unten auf der Grundlinie bei (0,0)."""
    tp = TextPath((0, 0), s, size=cap / 0.716, prop=FONT)   # Arial: Versalhoehe 0,716 em
    return CrossSection([p for p in tp.to_polygons() if len(p) > 2], FillRule.EvenOdd)


def label_lines(tile):
    """Mittlere Spalte von oben nach unten (Unterseite betrachtet): Logo | Nummer | Name + IDs."""
    if tile is None:
        return [("LEER", 18.0)], [(NAME, 5.5), ("ohne Muster", 5.5)]
    n = ck.MODUL.n_markers
    return [(f"T{tile:02d}", 18.0)], [(NAME, 5.5), (f"IDs {tile * n}-{tile * n + n - 1}", 5.5)]


def _block(lines, width):
    """Zeilen untereinander, jede mittig auf x=0; zu breite Zeilen werden kleiner, nie weggelassen."""
    parts, y = [], 0.0
    for txt, cap in reversed(lines):
        cs = text_cs(txt, cap)
        x0, _, x1, _ = _bounds(cs)
        if x1 - x0 > width:
            f = width / (x1 - x0)
            cs, cap = cs.scale((f, f)), cap * f
            x0, _, x1, _ = _bounds(cs)
        parts.append(cs.translate((-(x0 + x1) / 2, y)))
        y += cap + 3.5
    return CrossSection.batch_boolean(parts, OpType.Add)


def _centre(cs, cx, cy):
    x0, y0, x1, y1 = _bounds(cs)
    return cs.translate((cx - (x0 + x1) / 2, cy - (y0 + y1) / 2))


def label_cs(tile, width=54.0):   # schmaler als die Zelle: Anschraub-Sockel links und rechts der Nummer
    """Beschriftung der mittleren Zellspalte, wie man in Drucklage von oben (= Unterseite) draufschaut."""
    number, name = label_lines(tile)
    cx = 1.5 * RIB_PITCH
    return CrossSection.batch_boolean([
        _centre(logo_cs(30.0), cx, 2.5 * RIB_PITCH),
        _centre(_block(number, width), cx, 1.5 * RIB_PITCH),
        _centre(_block(name, width), cx, 0.5 * RIB_PITCH)], OpType.Add)


def nut_cut(x, y, rot, z0=SCREW_TIP - 1.0, z1=H - POCKET_D + 0.1):
    """Muttertasche (Sechskant, Flachseite zur Fuge, Ecken R0,4) + Schraubenloch z0..z1, Gebrauchslage."""
    ang = [math.radians(rot + 30 + 60 * j) for j in range(6)]
    hexa = _poly([(NUT_POCKET_AF / math.sqrt(3) * math.cos(a), NUT_POCKET_AF / math.sqrt(3) * math.sin(a)) for a in ang])
    nut = Manifold.extrude(fillet(hexa, R_NUT, 0), NUT_POCKET_D).translate((x, y, NUT_BOTTOM))
    hole = Manifold.cylinder(z1 - z0, CLEAR_D / 2, CLEAR_D / 2, SEG).translate((x, y, z0))
    return nut + hole


def chamfer_up(cs, z_top, c=CHAMFER):
    """Fasenkoerper: Querschnitt cs bei z_top - c, nach oben unter 45 Grad um c (+0,1 Ueberstand) aufgeweitet."""
    return Manifold.extrude(cs, 1e-3).minkowski_sum(Manifold.cylinder(c + 0.1, 0.0, c + 0.1, SEG)).translate((0, 0, z_top - c))


def chamfered_prism(cs, h, c=CHAMFER):
    """Prisma 0..h mit 45-Grad-Fase c an der Oberkante (cs konvex, im Druck liegt die Oberkante am Bett)."""
    return Manifold.batch_hull([Manifold.extrude(cs, h - c),
                                Manifold.extrude(cs.offset(-c, JoinType.Round, 2.0, SEG), 1e-3).translate((0, 0, h - 1e-3))])


def floor_chamfered_cut(cs, top, c=FLOOR_CHAMFER, n=20):
    """Zellen-Ausschnitt -0,01..top; die Kante zur Decke (top) bekommt eine 45-Grad-Fase c, in n Stufen (Material >= Fase)."""
    z_r = top - c
    parts = [Manifold.extrude(cs, z_r + 0.02).translate((0, 0, -0.01))]
    for i in range(n):
        z0, z1 = z_r + i * c / n, z_r + (i + 1) * c / n
        d = z1 - z_r
        slab = cs.offset(-d, JoinType.Round, 2.0, SEG)
        parts.append(Manifold.extrude(slab, z1 - z0 + (0.01 if i < n - 1 else 0.0)).translate((0, 0, z0)))
    return Manifold.batch_boolean(parts, OpType.Add)


def black_section(tile, square=SQUARE):
    """Schwarzes Muster (CrossSection, y nach oben wie in der Draufsicht), in Modulkoordinaten."""
    polys = [_rect(OFF + x, OFF + PAT - y - h, w, h) for g in ck.black_groups(tile, "voll", square, ck.MODUL) for x, y, w, h in g]
    return CrossSection(polys, FillRule.NonZero), outline()


def outline():
    sq = CrossSection.square((PITCH - GAP, PITCH - GAP)).translate((GAP / 2, GAP / 2))
    return fillet(sq, R_MODULE, 0)


def _edge_frames():
    """Je Kante: (Rotation Grad, Fugenpunkt-Funktion) - Fluegel zeigt ins Modul. Alle Taschen sind gleich."""
    # Fluegelprofil zeigt nach +x; Rotation dreht es so, dass es von der Kante ins Modul zeigt.
    return [
        (180, lambda s: (PITCH, s)),    # rechte Kante x=PITCH, Fluegel nach -x
        (270, lambda s: (s, PITCH)),    # hintere Kante y=PITCH, Fluegel nach -y
        (0, lambda s: (0.0, s)),        # linke Kante x=0, Fluegel nach +x
        (90, lambda s: (s, 0.0)),       # vordere Kante y=0, Fluegel nach +y
    ]


KEY_Z = H - RECESS - KEY_T          # Key-Unterkante im Kopf-Rahmen, wenn die Module anliegen


def flip(man):
    """Kopf-Rahmen -> Gebrauchslage: an z = H/2 spiegeln, Taschen und Keys liegen dann auf der Unterseite."""
    return man.mirror((0, 0, 1)).translate((0, 0, H))


@functools.cache
def _pocket():
    """Tasche in Key-Koordinaten (Fuge x=0): Keil wie der Key, Fluegel um END_GAP laenger, plus FIT, reicht TRAVEL
    unter den Key und ueber die Oberflaeche, Rand 45 Grad gefast. Die Haelfte jenseits der Fuge liegt ausserhalb des Moduls."""
    p = wedge(WING + END_GAP, -TRAVEL, KEY_T + RECESS + 0.1, FIT)
    top = KEY_T + RECESS
    return p + chamfer_up(p.slice(top - CHAMFER), top)


@functools.cache
def _pocket_edge_round(r=R_EDGE, dz=0.2):
    """Zusatz-Ausschnitt: die zwei Ecken, an denen die Tasche die Modulkante (x = GAP/2) trifft, mit r verrundet.
    Je Schicht dz: (Tasche + Aussenraum) schliessen, nur der neue Zwickel wird geschnitten; die Keilflanken bleiben exakt."""
    p = _pocket()
    z_lo, z_hi = p.bounding_box()[2], p.bounding_box()[5]
    outside = CrossSection.square((50.0, 100.0)).translate((GAP / 2 - 50.0, -50.0))
    parts, z = [], z_lo
    while z < z_hi - 1e-6:
        u = p.slice(min(z + dz / 2, z_hi - 1e-3)) + outside
        extra = u.offset(r, JoinType.Round, 2.0, SEG).offset(-r, JoinType.Round, 2.0, SEG) - u
        # nur die Zwickel an der Fuge; Rundungsrauschen der Polygon-Boegen am Fluegelende verwerfen
        extra = extra ^ CrossSection.square((r + 1.0, 100.0)).translate((GAP / 2 - 0.5, -50.0))
        if extra.area() > 1e-4:
            parts.append(Manifold.extrude(extra.offset(0.005, JoinType.Round, 2.0, SEG), min(dz, z_hi - z) + 0.01).translate((0, 0, z)))
        z += dz
    return Manifold.batch_boolean(parts, OpType.Add)


def pocket_top_cs(depth=0.01):
    """Taschenoeffnung depth unter der Oberflaeche (Key-Koordinaten in x/y)."""
    return _pocket().slice(KEY_T + RECESS - depth)


def _pocket_cuts(rot, xy):
    """Eine Key-Tasche an Fugenpunkt xy, Gebrauchslage (Unterseite): (Block-Umriss, [Tasche mit Fase, Mutter + Loch])."""
    x, y = xy
    c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return pocket_top_cs().rotate(rot).translate((x, y)).offset(3.0, JoinType.Round, 2.0, SEG), [
        flip((_pocket() + _pocket_edge_round()).rotate((0, 0, rot)).translate((x, y, KEY_Z))),
        flip(nut_cut(x + SCREW_X * c, y + SCREW_X * sn, rot))]


def probe_solids(length=50.0, depth=30.0):
    """Probestueck: zwei volle Randbloecke mit Keil-Tasche und Muttertaschen (A rechte Kante, B linke Kante).
    Gebrauchslage, B direkt rechts neben A wie im Raster."""
    pieces = []
    for idx, x_edge, x0 in ((0, PITCH - GAP / 2, PITCH - GAP / 2 - depth), (2, GAP / 2, GAP / 2)):
        rot, at = _edge_frames()[idx]
        box = fillet(_poly(_rect(x0, KEY_POS[0] - length / 2, depth, length)), R_MODULE, 0)
        pieces.append(chamfered_prism(box, H) - Manifold.batch_boolean(_pocket_cuts(rot, at(KEY_POS[0]))[1], OpType.Add))
    return pieces[0], pieces[1].translate((PITCH, 0, 0))


def module_solids(tile, square=SQUARE):
    """(weiss, schwarz|None) in Gebrauchslage: Unterseite z=0, Muster oben z=H."""
    out = outline()
    solid = chamfered_prism(out, H)
    # Unterseite aushoehlen: Rand, Rippen, Bloecke um die Taschen und Sockel der Anschraub-Muttern bleiben stehen
    keep = [CrossSection.square((PITCH, PITCH)) - out.offset(-WALL, JoinType.Miter)]
    for k in (1, 2):
        keep.append(_poly(_rect(k * RIB_PITCH - RIB / 2, 0, RIB, PITCH)))
        keep.append(_poly(_rect(0, k * RIB_PITCH - RIB / 2, PITCH, RIB)))
    keep += [CrossSection.circle(MOUNT_D / 2, SEG).translate(xy) for xy in MOUNT_XY]
    cuts = [flip(nut_cut(x, y, 0, H - MOUNT_HOLE_TOP, H + 0.1)) for x, y in MOUNT_XY]
    hc = HOLE_CHAMFER + 0.1
    cuts += [Manifold.cylinder(hc, CLEAR_D / 2 + hc, CLEAR_D / 2, SEG).translate((x, y, -0.1)) for x, y in MOUNT_XY]
    for rot, at in _edge_frames():
        for s in KEY_POS:
            block, c = _pocket_cuts(rot, at(s))
            keep.append(block)
            cuts += c
    hollow = fillet(out.offset(-0.01, JoinType.Miter) - CrossSection.batch_boolean(keep, OpType.Add), R_CELL, 0)
    solid = solid - floor_chamfered_cut(hollow, H - SKIN)
    solid = solid - Manifold.batch_boolean(cuts, OpType.Add)
    # Beschriftung schwarz und flaechenbuendig in der Deckhaut (Leo 06.12.2026). In Drucklage lesbar -> in
    # Gebrauchslage an y gespiegelt (to_print: y -> PITCH - y)
    label = label_cs(tile).mirror((0, 1)).translate((0, PITCH))
    ink = Manifold.extrude(label, LABEL_H).translate((0, 0, H - SKIN))
    solid = solid - Manifold.extrude(label, LABEL_H + 0.1).translate((0, 0, H - SKIN - 0.1))
    if tile is not None:
        black, _ = black_section(tile, square)
        solid = solid - Manifold.extrude(black, DEPTH + 0.1).translate((0, 0, H - DEPTH))
        ink = ink + Manifold.extrude(black, DEPTH).translate((0, 0, H - DEPTH))
    return solid, ink


def key_solid():
    """Key in Gebrauchs- = Drucklage: Unterseite z=0 (schmal), Fuge bei x=0, Senkungen oben."""
    k = wedge(WING, 0.0, KEY_T)
    c = CHAMFER   # Fase an der Unterkante (liegt am Bett)
    foot = Manifold.extrude(k.slice(c).offset(-c, JoinType.Round, 2.0, SEG), 1e-3).minkowski_sum(Manifold.cylinder(c, 0.0, c, SEG))
    k = (k - Manifold.cube((60, 60, c)).translate((-30, -30, -0.01))) + foot
    for sx in (-SCREW_X, SCREW_X):
        k = k - Manifold.cylinder(KEY_T + 0.2, CLEAR_D / 2, CLEAR_D / 2, SEG).translate((sx, 0, -0.1))
        k = k - Manifold.cylinder(CB_DEPTH + 0.1, CB_D / 2, CB_D / 2, SEG).translate((sx, 0, KEY_T - CB_DEPTH))
    return k


def key_placed(rot, at, s, dz=0.0):
    """Key in Gebrauchslage (von unten eingesetzt) an Kante (rot, at) bei Kantenposition s; dz > 0 = weiter heraus."""
    x, y = at(s)
    return flip(key_solid().rotate((0, 0, rot)).translate((x, y, KEY_Z + dz)))


def to_print(man):
    """Modul in Drucklage: Muster nach unten (180 Grad um X), Unterseite des Drucks z=0."""
    return man.rotate((180, 0, 0)).translate((0, PITCH, H))


def write_stl(path, man):
    m = man.to_mesh()
    v = np.asarray(m.vert_properties, np.float32)[:, :3]
    f = np.asarray(m.tri_verts, np.int64)
    tri = v[f]
    n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12)
    rec = np.zeros(len(f), dtype=[("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")])
    rec["n"], rec["v"] = n, tri
    with open(path, "wb") as fh:
        fh.write(b"charuco modul".ljust(80, b" "))
        fh.write(np.uint32(len(f)).tobytes())
        fh.write(rec.tobytes())


def key_count(cols, rows):
    return 2 * ((cols - 1) * rows + cols * (rows - 1))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--raster", help="z. B. 6x4: Module T0..T(n-1), unbedrucktes Modul und Key")
    g.add_argument("--module", help="Liste, z. B. 0,5,7")
    ap.add_argument("--key", action="store_true", help="Key mitschreiben")
    ap.add_argument("--probe", action="store_true", help="Probestueck Key + Mutter (2 Randbloecke) mitschreiben")
    ap.add_argument("--ausgabe", default=str(Path(__file__).parent / "stl"))
    a = ap.parse_args()
    out = Path(a.ausgabe)
    out.mkdir(parents=True, exist_ok=True)
    if a.raster:
        cols, rows = (int(v) for v in a.raster.lower().split("x"))
        tiles = range(cols * rows)
        if cols * rows > ck.MODUL.max_tiles:
            raise SystemExit(f"{cols * rows} Module, IDs reichen fuer {ck.MODUL.max_tiles}")
    else:
        tiles = [int(v) for v in a.module.split(",")] if a.module else []
    vol_w = vol_b = 0.0
    for t in tiles:
        w, b = module_solids(t)
        write_stl(out / f"modul_T{t:02d}_weiss.stl", to_print(w))
        write_stl(out / f"modul_T{t:02d}_schwarz.stl", to_print(b))
        vol_w, vol_b = w.volume(), b.volume()
        print(f"T{t:02d}")
    if a.raster or a.probe:
        A, B = probe_solids()
        write_stl(out / "probe_key_mutter.stl", to_print(A + B.translate((20, 0, 0))))
    if a.raster or a.key or not tiles:
        lw, lb = module_solids(None)
        write_stl(out / "modul_leer_weiss.stl", to_print(lw))
        write_stl(out / "modul_leer_schwarz.stl", to_print(lb))
        write_stl(out / "key.stl", key_solid())
    if a.raster:
        n = key_count(cols, rows)
        print(f"Raster {cols} x {rows} = {cols * PITCH:.0f} x {rows * PITCH:.0f} mm, {cols * rows} Module, {n} Keys, "
              f"{2 * n} Schrauben M3x8 ISO 4762; {10 * cols * rows} Muttern M3 ISO 4032 (10 je Modul: 8 Keys, 2 zum Anschrauben, "
              f"Druckpause: orca_slice.py --pause {PAUSE_Z:.1f}, eine Schicht vor der Bruecke bei {NUT_TOP:.1f} mm)")
    if vol_w:
        print(f"je Modul {vol_w / 1000:.0f} cm3 weiss + {vol_b / 1000:.1f} cm3 schwarz (voll gerechnet, PLA ca. {1.24 * (vol_w + vol_b) / 1000:.0f} g)")


if __name__ == "__main__":
    main()
