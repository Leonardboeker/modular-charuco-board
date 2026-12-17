# ChArUco-Board (Tisch + Werkzeugfoto) und Foto → Kontur

[English](README.md) · **Deutsch**

<p align="center"><img src="docs/img/render_grid.jpg" width="80%" alt="Sechs zusammengesetzte ChArUco-Module"></p>

Stand 05.12.2026. Ein System für zwei Zwecke: Valldaura-Tisch und Werkzeug-Fotos für Einleger (Systainer³ S 76, innen 258 × 164 × 67 mm).
Übersicht als Bild: `beispiel/module_vorschau.png`, weitere Bilder in `docs/img/`. Verbinder-Recherche: `recherche/reports/Seitenverbinder für gedruckte Module.md`.

## Konzept

- **Jede Kachel/jedes Modul ist ein eigenes ChArUco-Board mit eigenem ID-Bereich** (DICT_5X5_1000). Die Software erkennt an den IDs, welches Modul sie sieht. Nichts muss exakt gestoßen werden.
- **Raster:** `--raster` legt alle sichtbaren Module nominal ins 225-mm-Raster und rechnet eine Entzerrung aus allen Ecken. Die Keil-Keys ziehen die Module Kante an Kante, das Raster summiert sich laut Fehlerbudget aber auf etwa 0,6 mm (3σ) über den Tisch (Bericht, eigene Rechnung).
- **Voll für den Tisch, frei für Werkzeuge.** Unter dem Werkzeug stört das Muster. A3-Papier: Modus `rahmen`. Module: ein oder zwei unbedruckte Module (`modul_leer_weiss.stl`) einsetzen.

| Variante | Muster | Marker | max. Anzahl | Wann |
|---|---|---|---|---|
| A3-Papier `rahmen` / `voll` | 16 × 11 Quadrate (400 × 275 auf 420 × 297) | 88 | 11 | sofort druckbar, Schreibtisch |
| 3D-Modul | 8 × 8 Quadrate (200 mm) auf 225 × 225 × 15 mm, 12,5 mm weißer Rand | 32 | 31 | Tisch, dauerhaft |

Quadrat 25 mm, Marker 18 mm, kleinste Markerzelle 2,57 mm (rund 6 Bahnen der 0,4er-Düse). Der Selbsttest liest das Muster auch noch, wenn die schwarze Fläche um 0,2 mm wächst oder schrumpft (Farbverlauf beim Druck).

## Dateien

| Datei | Zweck |
|---|---|
| `charuco_kacheln.py` | A3-PDFs (vektor, mm-genau), Profile `A3` und `MODUL` |
| `pdf/charuco_A3_rahmen_T0-T8.pdf`, `..._voll_...pdf` | je 9 Seiten, Seite = Kachel T0…T8 |
| `modul_3d.py` | STL-Generator für Module und Keys |
| `stl/` | `modul_T00…T23_weiss.stl` + `_schwarz.stl`, `modul_leer_weiss.stl`, `key.stl`, `probe_key_mutter.stl` (alle in Drucklage). `_alt_eckverschluss/` ist der verworfene Eck-Drehverschluss. Im GitHub-Repo liegen nur `key.stl` und `probe_key_mutter.stl`; die Module erzeugt `python modul_3d.py --raster 6x4` |
| `werkzeug_kontur.py` | Foto → Kontur (DXF + SVG in mm, Debug-Bild) |
| `selftest.py` | Selbstcheck: PDFs, Modulmuster, Key-Passung, Pipeline mit bekanntem Rechteck |
| `vorschau_module.py` | baut `beispiel/module_vorschau.png` |
| `beispiel/` | **synthetische** Probefotos, deren Ausgaben, `module_vorschau.png` |
| `recherche/` | Recherche Seitenverbinder (Notizen + Bericht) |

## Zielgeometrie Tisch

- **6 × 4 Module = 1350 × 900 mm**, 24 Module (T0…T23, IDs 0…767). Neu erzeugen: `python modul_3d.py --raster 6x4`.
- Die Tischplatte steht in der Rhino-Datei der Zelle mit 1263,8 × 899,7 mm; vor Ort ist das **nicht gemessen**. In der Tiefe passen genau 4 Module. In der Breite stehen 6 Module je 43 mm über; 5 Module (1125 mm) würden 139 mm frei lassen. Ist der Tisch anders: `--raster` ändern, bis 31 Module reichen die IDs.
- Stückliste 6 × 4: 24 Module, **76 Keys, 152 Schrauben M3×8 (ISO 4762), 240 Muttern M3 (ISO 4032 / DIN 934)**, 10 je Modul (8 für Keys, 2 zum Anschrauben), beim Druck eingelegt.
- Das Raster liegt vollflächig auf der Tischplatte. Ebenheit kommt aus Auflage und Platte, nicht aus dem Verbinder (Bericht).

## 3D-Module drucken

Modul: 224,9 × 224,9 × 15 mm, unten verrippt (Rand 3 mm, Rippen alle 75 mm), Deckhaut 2,4 mm, Muster 0,6 mm tief eingelegt. Etwa 180 cm³ weiß + 17 cm³ schwarz, **rund 240 g PLA** je Modul, 24 Module ≈ 6 kg.

1. In OrcaSlicer (Hausstandard) `modul_Txx_weiss.stl` und `modul_Txx_schwarz.stl` **zusammen** laden, Frage „als ein Objekt mit mehreren Teilen" mit Ja, Teil `_schwarz` schwarzes, `_weiss` weißes Filament.
2. **Druckpause für die Muttern:** `orca_slice.py … --pause 5.6`, also nach der Schicht 5,4 (0,3er) bzw. 5,6 (0,2er). Die Taschen gehen bis 6,0. Die Pause liegt bewusst eine Schicht vor der Brücke: Die Mutter (2,4 mm) liegt dann schon ganz in der 2,6–2,8 mm tiefen offenen Tasche, die nächste Schicht druckt nur Wände um sie, erst danach kommt die Brücke. Das stimmt auch dann, wenn Orca die Schicht um eins anders zählt. Im Fenster geht es per Rechtsklick am Schichtregler. In der Pause 10 Muttern M3 flach einlegen (Pinzette, plan in der Tasche), weiterdrucken.
3. Die STLs liegen schon in **Drucklage: Muster nach unten.** So wird die Musterseite so eben wie das Bett und auf der Texturplatte matt (keine Spiegelung für die Kamera). Die Rippen und die Key-Taschen sind oben, nichts braucht Stützen. Die Taschen stehen auf vollem Material, nur über den Muttern wird gebrückt.
4. Geslict mit 0,6er-Düse, 0,3 mm Schicht, matt-PLA, **6 Wände** (Leo: mindestens 6 Linien um die Muttern; die Sockel der Anschraub-Muttern sind dafür 14 mm dick), 15 % Füllung, ohne Prime Tower, Texturplatte. Statt Modifier gilt das für das ganze Teil: Wände und Rippen sind ohnehin dünn, es kostet kaum Material. Fertig geslict: `druck/modul_T07_X1C06_PLAMatte.gcode.3mf` (ein Objekt, Weiß + Schwarz, 4 h 22 min, 210 g + 25 g, Pause drin).
5. Keys: `key.stl` in **PETG**, flach, 100 % Füllung, 76 Stück für 6 × 4.
6. **Erst testen, in zwei Stufen:**
   - `probe_key_mutter.stl` (zwei Randblöcke 30 × 50 × 15 mm mit je einer Keil-Tasche und Mutter, gleiche Pause) + 1 `key.stl`. Fertig geslict: `druck/probe_key_mutter_X1C06_PLAMatte.gcode.3mf` (X1C 0,6er Düse, Pause drin). Prüfen: Blöcke mit dem Muster nach unten 0,3 mm auseinander legen, Key von oben (= Unterseite) einlegen, Schrauben anziehen. Die Fuge muss zugehen und der Key danach 0,2–0,6 mm hinter der Unterseite sitzen. Steht er über, `FIT` in `modul_3d.py` erhöhen (0,05 mehr senkt ihn um etwa 0,2 mm). Liegt er auf dem Boden auf, bevor die Fuge zu ist, `FIT` verringern.
   - Passt das: Probefeld T00 + T01 + 2 Keys, Fuge und Ebenheit messen (Testliste im Bericht, Punkte 1–5), dann erst die Serie.
   - Ändert sich ein Spiel, nur die Konstanten in `modul_3d.py` anpassen und neu erzeugen, `selftest.py` laufen lassen.

## Seitenverbinder (Schmetterlings-Key mit Keil)

- **Keys sitzen auf der Unterseite (Leo 06.12.2026):** Die Musterseite bleibt durchgehend geschlossen, keine Tasche, kein Schraubenkopf im Bild.
- Doppel-Schwalbenschwanz, 5,8 mm dick, an der breiten Seite Hals 10 mm, Flügel 10 mm, Flanken 30° im Grundriss. Je Kante 2 Keys, 40 mm von den Ecken.
- **Keil (Leo 06.12.2026):** Die Flanken stehen 15° schräg, der Key ist an der Unterseite breiter. Beim Anziehen wandert er tiefer in die Tasche und zieht beide Module zur Fuge: je mm Weg schließt sich die Fuge um etwa 0,5 mm. Hinter dem Key sind 0,8 mm Luft, das reicht für 0,43 mm offene Fuge. Er sitzt 0,4 mm hinter der Unterseite, das Raster liegt also auf den Rippen und kippelt nicht. Das Flügelende hat 0,8 mm Luft, damit es nicht auseinanderdrückt.
- Die **Lage bestimmen jetzt die Modulkanten**, nicht mehr das Spiel im Key: Der Keil zieht Kante an Kante. Deshalb sind alle Taschen gleich (vorher Press- und Gleitsitz), und die Module sind nur noch 0,1 mm kleiner als das Raster (vorher 0,3). Das Rastermaß ist damit die echte Modulbreite. Nach dem ersten ganzen Modul nachmessen und bei Bedarf `GAP` anpassen.
- **Montage mit dem Muster nach unten:** Module mit der Musterseite auf einen ebenen, sauberen Tisch legen (Decke drunter gegen Kratzer) und von Hand zusammenschieben, Keys einlegen, je Key zwei M3×8 durch die Senkungen in die eingedruckten Muttern, abwechselnd anziehen. Dann das ganze Raster umdrehen. Lösen: umdrehen, Schrauben raus, Key heraushebeln. Ein einzelnes Modul lässt sich nicht mehr an Ort und Stelle tauschen.
- **Zylinderkopf (ISO 4762), nicht Senkkopf** (Leo 05.12.2026 bestätigt): Der flache Kopf drückt den Key nur nach unten, die Lage bestimmen die Keil-Flanken und die Modulkanten. Ein Senkkopf zentriert auf das Loch und würde gegen die Flanken ziehen; sein Konus spaltet außerdem den 5,8 mm dünnen Key leichter. Der Kopf sitzt in der 3,2 mm tiefen Senkung im Key.
- Mutter statt Ruthex (Leo 05.12.2026): Über jedem Taschenboden liegt 2 mm Material, dahinter eine Sechskanttasche SW 5,8 × 3,2 mm (Ecken R0,4, Maße nach `_standards/3d-druck/SCHRAUBLOECHER.md`). Die Schraube zieht die Mutter gegen diese 2 mm; angezogen ragt die Spitze 0,2 mm aus der Mutter (voller Eingriff), vor dem Anziehen greift sie noch 1,8 mm. Das Loch endet 2,4 mm unter der Musterseite. Kein Lötkolben, nichts dreht mit.
- **Anschrauben von unten (Leo 06.12.2026):** zwei Muttern M3 auf den Rippen links und rechts der Modulnummer, 75 mm Abstand, mittig, in 14-mm-Sockeln (6 Wandlinien). Gleiche Höhe wie die Key-Muttern, also dieselbe Pause. Schraube von unten durch 9 mm Sockel, Länge = Dicke des Halters + 11 bis 12,5 mm (mit Scheiben passend machen). Das Loch endet 2,4 mm unter dem Muster. Das Material zwischen Mutter und Schraubenkopf wird nach der Pause gebrückt: für eine Halterung reicht das, als Last nicht gemessen.
- **Fasen statt Stufen (Leo 06.12.2026):** 0,4 mm × 45° an der Musterkante der Module (liegt im Druck am Bett), am Rand der Key-Taschen und an der schmalen Seite des Keys. Ersetzt die frühere Elefantenfuß-Stufe. Dazu: **2-mm-Fase** zwischen Rippen, Rand, Sockeln und Deckhaut (im Druck nach oben schmaler, also ohne Überhang), **R1** an den zwei Ecken, an denen jede Key-Tasche die Modulkante trifft (Keilflanken unverändert) und **0,6-mm-Fase** am Eingang der Anschraub-Löcher, damit die Schraube von selbst hineinrutscht.
- Verrundet: Key-Ecken R1,5 an der schmalsten Stelle (Taschen auf derselben Keilfläche plus 0,05 Spiel), Modulecken R3, Rippenzellen R2, Muttertaschen R0,4. Scharf bleibt nur das ChArUco-Muster, weil die Kamera genau diese Ecken misst.
- Warum so und nicht anders (Bericht): Magnete, Snap-Fit und Drehverschluss haben keine belegte Praxis oder kriechen. Nut-Feder über die ganze Kante lässt sich im Raster nicht montieren. Schrauben brauchen mehr als 6 mm Material, deshalb 15 mm verrippte Module.

## Unterseite: Logo und Name

In der mittleren Zellspalte jedes Moduls, von oben nach unten: Logo | Modulnummer (`T07`) | `ChArUco-Raster` und ID-Bereich, je in eigener Zelle (Leo 05.12.2026), **schwarz und flächenbündig** 0,6 mm tief in der Deckhaut (Leo 06.12.2026; liegt in `_schwarz.stl`, auch beim leeren Modul). In Drucklage sind das die obersten zwei Schichten der Deckhaut; dreht man das Modul um, liest sie sich richtig. Das leere Modul trägt `LEER`. Name ändern: `NAME` in `modul_3d.py`. Logo: `#1_Website/CI/LOGO.svg` (Pfade in `LOGO_D` übernommen). Der Selbsttest prüft Lesrichtung, Lage in den Zellen, Punzen ≥ 0,6 mm und Striche ≥ 0,8 mm.

## Acryl obendrauf?

**Entschieden (Leo 05.12.2026): kein Acryl.** Das Austauschbare ist schon das Modul. Ein zerkratztes Modul druckst du für etwa 240 g PLA neu, die IDs bleiben dieselben. Eine lose Acrylscheibe über dem Raster wäre möglich, hat aber drei Haken:
- Glänzendes Acryl spiegelt Lampen in die Kamera, dann fehlen Marker.
- Das Muster liegt 2–3 mm unter der Oberfläche, die Werkzeugauflage also höher (als `--hoehe` mitgeben).
- Bei schrägem Blick verschiebt die Brechung das Muster um grob 0,3 mm (3 mm Acryl, 20°; eigene Abschätzung).

Wenn doch: einseitig mattes Acryl mit der matten Seite nach oben testen, oder entspiegeltes.

## A3-Papier drucken (für Schreibtisch-Tests sofort)

1. A3, **„Tatsächliche Größe" / 100 %**, mattes Papier.
2. 100-mm-Balken unten links nachmessen, bei Abweichung `--quadrat <gemessen>`.
3. Auf eine starre, ebene Platte kleben (3 mm Forex/MDF/Dibond).

## Foto → Kontur

Foto: Werkzeug flach auf die freie Fläche, die ganze freie Fläche samt umgebenden Markern im Bild. Handy möglichst senkrecht darüber, weit weg und mit 2×/3× Tele. Diffuses Licht, kein Blitz.

```powershell
cd charuco
# A3-Rahmenkachel
python werkzeug_kontur.py foto.jpg --hoehe 25 --offset 1.0 --ausrichten
# 3D-Module, Raster 4 x 3, Module 5 und 6 unbedruckt
python werkzeug_kontur.py foto.jpg --raster 4x3 --leer 5,6 --hoehe 25 --offset 1.0 --ausrichten
```

- `--hoehe`: Werkzeugdicke in mm (Messschieber), rechnet die Parallaxe heraus. Braucht die Brennweite aus EXIF oder `--f35`. Ohne Korrektur liegt der Fehler bei 25 mm Dicke und 1 m Abstand bei etwa 5 mm.
- `--offset`: Spiel rundum, eigene DXF-Ebene `KONTUR_OFFSET`.
- `--ausrichten`: längste Seite auf X. Der Ursprung ist immer die linke untere Ecke.
- Bei Modulen zählt der 12,5-mm-Rand mit den Keys nicht zur Werkzeugfläche. Liegen zwei leere Module nebeneinander, sitzen in ihrer Fuge Keys: diese weiß drucken, sonst erscheinen sie als Objekt.
- Ausgabe neben dem Foto: `_kontur.dxf`, `_kontur.svg`, `_debug.jpg` (grün = Kontur, blau = Offset). Das Skript meldet, ob die Kontur in die S 76 passt.

## Selbsttest

```powershell
python selftest.py                  # alles prüfen
python selftest.py --foto-schreiben # zusätzlich die synthetischen Probefotos nach beispiel/
```

Stand 05.12.2026: alles OK.
- Rechteck 120 × 50 mm, gemessen auf ±0,3 mm. Abstand zur Sollkontur 0,5–0,8 mm, davon das meiste Eckenrundung.
- Bei den Modulen sind die Module im Test zufällig um ±0,2 mm verschoben.
- Muster bleibt lesbar bei ±0,2 mm Farbkante.
- Key-Passung, Montage von oben, Muttertasche (Schichtgrenze, Wandstärke, Schraubeneingriff) und Beschriftung stimmen am Modell.

## Grenzen und Ungeprüftes

- **Gedruckt und mit echtem Foto getestet ist bisher nur Modul T00** (06.12.2026, 0,6er Düse, PLA Matte): 32/32 Marker, 49/49 ChArUco-Ecken, Rest nach Homographie 0,20 mm RMS, nie eine falsche ID; erkennt ab etwa 2 px/mm alles. Keys, Fuge und ganzes Raster sind noch nicht gedruckt geprüft, die Foto→Kontur-Läufe noch synthetisch.
- Key-Maße, Spiele und Flankenwinkel sind Startwerte aus dem Bericht, keine belegte Norm. Verzug einer 225-mm-Platte ist in keiner Quelle gemessen. Der Testdruck entscheidet.
- PLA schrumpft (0,2–0,5 % laut Foren). Rastermaß nach dem Druck messen; `--quadrat` skaliert Muster und Raster gemeinsam.
- Die Parallaxe-Korrektur nimmt senkrechte Werkzeugwände an. Linsenverzeichnung wird nicht korrigiert.
- Nicht gebaut: Einmessen der tatsächlichen Modullagen aus Fotos (macht die Fugenfehler von etwa 0,6 mm unschädlich), Tisch in Roboterkoordinaten, Einleger selbst.

## Lizenz

© 2026 Leonard Böker. [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): nutzen, nachdrucken und verändern mit Namensnennung, aber nicht kommerziell. Kommerzielle Nutzung nur mit schriftlicher Zustimmung. Text: `LICENSE`.
