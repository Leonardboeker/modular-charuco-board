# Modular ChArUco Board

**English** · [Deutsch](README.de.md)

[![License: CC BY-NC 4.0](https://img.shields.io/badge/License-CC%20BY--NC%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc/4.0/)
![Python 3](https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-ArUco-5C3EE8?logo=opencv&logoColor=white)
![3D printed](https://img.shields.io/badge/3D%20printed-PLA%20%2B%20PETG-orange)

A **3D-printed, modular camera-calibration surface** built from 225 mm tiles. Every tile is its own ChArUco board with its own marker IDs, so a camera always knows which tile it is looking at. Tiles lock together on the underside with wedge-shaped butterfly keys, leaving the pattern side flat and uninterrupted.

The same system turns a phone photo of a tool lying on the board into a **true-scale outline (DXF + SVG in mm)**, for example to cut foam inserts.

<p align="center">
  <img src="docs/img/render_grid.jpg" width="88%" alt="Render of six assembled ChArUco modules">
</p>

<table>
  <tr>
    <td width="50%"><img src="docs/img/render_pattern.jpg" alt="Pattern side of one module"></td>
    <td width="50%"><img src="docs/img/render_underside.jpg" alt="Underside of one module"></td>
  </tr>
  <tr>
    <td align="center"><sub>Pattern side: 8 × 8 ChArUco squares, two colours in one print</sub></td>
    <td align="center"><sub>Underside: ribs, key pockets, nut bosses, tile number</sub></td>
  </tr>
</table>

## Highlights

- **One board per tile.** 8 × 8 squares of 25 mm on a 225 × 225 × 15 mm module, dictionary `DICT_5X5_1000`, 32 markers per tile. Up to 31 tiles get unique IDs, so tiles never have to be placed in a fixed order.
- **Flat pattern, joints underneath.** The pattern is printed face-down on a textured bed: as flat as the build plate and matte, with no reflections for the camera. Ribs, key pockets and nuts are all on the back.
- **Wedge keys pull the tiles together.** The key flanks are angled at 15°. Tightening two M3 screws drives the key deeper and closes the joint (about 0.5 mm of joint per mm of travel). Nuts are dropped in during a print pause, so no heat inserts are needed.
- **Blank tiles for tool photos.** Replace one or two tiles with unprinted ones (`modul_leer`). The tool sits on the blank area, the surrounding markers do the measuring.
- **Paper version included.** A3 tiles as vector PDFs for desk tests, in `frame` (open centre) and `full` layouts.
- **Self-test.** `selftest.py` checks the PDFs, module patterns, key fit, nut pockets, text legibility and the whole photo pipeline against synthetic photos with known geometry.

## Real-world test (module T00)

Printed on a Bambu Lab X1C with a 0.6 mm nozzle at 0.3 mm layers in matte PLA, photographed by hand with a phone at about 45°, then tested at reduced resolution and with added blur, noise and low contrast:

| Condition | Markers | ChArUco corners | Residual after homography (RMS / max) |
|---|---|---|---|
| Original photo (7.2 px/mm) | 32/32 | 49/49 | 0.20 / 0.47 mm |
| Half resolution (3.6 px/mm) | 32/32 | 49/49 | 0.19 / 0.51 mm |
| 1.8 px/mm | 32/32 | 49/49 | 0.20 / 0.54 mm |
| 1.3 px/mm | 28/32 | 41/49 | 0.28 / 1.04 mm |
| Blur, noise σ 12, 35 % contrast | 30–32/32 | 46–49/49 | ≈ 0.20 mm |

No marker was ever decoded with a wrong ID. Above roughly **2 px/mm** everything is found: a 12 MP photo of three modules (675 mm) gives about 6 px/mm, of six modules (1350 mm) about 3 px/mm.

The smallest marker cell is 2.57 mm, about six lines of a 0.4 mm nozzle. With a 0.6 mm nozzle the marker corners round off slightly (on average 0.33 mm); the pipeline measures on the chessboard corners, which stay sharp.

## The module

<table>
  <tr>
    <td width="62%"><img src="docs/img/overview.png" alt="Layout overview"></td>
    <td width="38%"><img src="docs/img/render_key.jpg" alt="Butterfly wedge key"></td>
  </tr>
  <tr>
    <td align="center"><sub>Layout of the 6 × 4 table, module underside, key and section through a joint</sub></td>
    <td align="center"><sub>Butterfly key (PETG, 5.8 mm), two M3 × 8 socket-head screws</sub></td>
  </tr>
</table>

| | A3 paper (`rahmen` / `voll`) | 3D module |
|---|---|---|
| Pattern | 16 × 11 squares (400 × 275 mm on A3) | 8 × 8 squares (200 mm) on 225 × 225 × 15 mm, 12.5 mm white margin |
| Markers per tile | 88 | 32 |
| Max. tiles with unique IDs | 11 | 31 |
| Square / marker | 25 mm / 18 mm | 25 mm / 18 mm |
| Use | print now, desk tests | permanent table surface |

**Reference table: 6 × 4 modules = 1350 × 900 mm.** 24 modules (T00–T23, IDs 0–767), 76 keys, 152 screws M3 × 8 (ISO 4762), 240 nuts M3 (ISO 4032), 10 per module. About 240 g of PLA per module (210 g white + 25 g black), around 4 h 20 min each on a 0.6 mm nozzle.

## Quick start

```bash
git clone https://github.com/Leonardboeker/modular-charuco-board.git
cd modular-charuco-board
pip install -r requirements.txt
```

**Generate files**

```bash
python charuco_kacheln.py                 # A3 PDFs -> pdf/
python modul_3d.py --raster 6x4 --key     # module STLs T00..T23, blank module and key -> stl/
python modul_3d.py --module 0 --probe     # a single module plus the key/nut test piece
python selftest.py                        # check everything
```

**Photo → outline**

Lay the tool flat on the blank area, keep the blank area and the surrounding markers in frame. Shoot from as high and as square-on as possible, with 2× or 3× zoom and diffuse light.

```bash
# A3 frame tile
python werkzeug_kontur.py photo.jpg --hoehe 25 --offset 1.0 --ausrichten
# 3D modules in a 4 x 3 grid, modules 5 and 6 blank
python werkzeug_kontur.py photo.jpg --raster 4x3 --leer 5,6 --hoehe 25 --offset 1.0 --ausrichten
```

| Option | Meaning |
|---|---|
| `--hoehe` | Tool thickness in mm; corrects parallax (needs the focal length from EXIF or `--f35`). Without it the error is about 5 mm for a 25 mm tool at 1 m. |
| `--offset` | Clearance all round, on its own DXF layer `KONTUR_OFFSET` |
| `--ausrichten` | Rotate the longest side onto X; origin is always bottom left |
| `--quadrat` | Measured square size after printing (nominal 25 mm), scales pattern and grid together |

Output next to the photo: `_kontur.dxf`, `_kontur.svg` and `_debug.jpg` (green = outline, blue = offset).

<table>
  <tr>
    <td width="50%"><img src="docs/img/tool_contour_debug.jpg" alt="Debug output of the outline pipeline"></td>
    <td width="50%"><img src="docs/img/a3_frame_tile.png" alt="A3 frame tile PDF"></td>
  </tr>
  <tr>
    <td align="center"><sub>Pipeline debug image on a synthetic photo (120 × 50 mm test rectangle, measured within ±0.3 mm)</sub></td>
    <td align="center"><sub>A3 frame tile: open centre for the tool, 100 mm scale bar to check the print</sub></td>
  </tr>
</table>

## Printing

1. Load `modul_Txx_weiss.stl` and `modul_Txx_schwarz.stl` **together** as one object with two parts: `_weiss` in white, `_schwarz` in black.
2. The STLs are already in **print orientation, pattern face-down**. Nothing needs supports.
3. Tested settings: 0.6 mm nozzle, 0.3 mm layers, matte PLA, 6 walls, 15 % infill, textured PEI plate, 6 mm brim against warping in the corners.
4. **Add a pause at 5.6 mm** and drop 10 M3 nuts flat into the hex pockets. The pause sits one layer before the bridge over the nuts.
5. Keys: `key.stl` in PETG, flat, 100 % infill.
6. **Test first:** print `probe_key_mutter.stl` (two edge blocks with one pocket each) and one key. The joint must close and the key should end 0.2–0.6 mm below the underside. If it sticks out, raise `FIT` in `modul_3d.py`; if it bottoms out before the joint closes, lower it.

**Assembly:** pattern face-down on a clean, flat table, push the modules together, insert the keys, tighten both screws of each key alternately, flip the whole grid.

## Files

| File | Purpose |
|---|---|
| `charuco_kacheln.py` | A3 PDFs (vector, mm-accurate), board profiles `A3` and `MODUL` |
| `modul_3d.py` | STL generator for modules, blank module, key and test piece (manifold3d) |
| `werkzeug_kontur.py` | Photo → outline (DXF + SVG in mm, debug image) |
| `selftest.py` | Self-test of PDFs, patterns, key fit and the full pipeline |
| `test_erkennung_druck.py` | Detection test on real photos of a printed module |
| `vorschau_module.py` | Builds the layout overview image |
| `pdf/` | Ready-to-print A3 tiles T0–T8 |
| `stl/` | `key.stl` and `probe_key_mutter.stl`; module STLs are generated (about 650 MB for 6 × 4) |
| `beispiel/` | Synthetic test photos and their outputs |
| `recherche/` | Research on edge connectors for printed tiles (German) |

The full design notes, tolerances and rationale are in the [German README](README.de.md).

## Limits

- So far only module T00 has been printed and tested with real photos. Keys, joints and a full grid have not been verified in print yet; the photo-to-outline runs are synthetic.
- Key dimensions and clearances are starting values from research, not an established standard. PLA shrinks by roughly 0.2–0.5 %: measure the printed grid and pass `--quadrat`.
- Parallax correction assumes vertical tool walls. Lens distortion is not corrected.

## License

© 2026 Leonard Böker. Licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): you may use, print, share and adapt it with attribution, but **not for commercial purposes**. Commercial use requires written permission. See [`LICENSE`](LICENSE).
