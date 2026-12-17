# Ebenheit, Verzug, Positionsgenauigkeit und Referenzflächen für modulare gedruckte Plattenraster (ca. 225 x 225 x 6 mm Kacheln, Gesamtfläche bis ca. 1264 x 900 mm)

Stand der Recherche: 2026-12-05. Sprache: Deutsch. Eigene Rechnungen sind als "Eigene Abschätzung" markiert und nicht quellenbelegt. Wichtigster Gesamtbefund vorab: Zu Verzug von **225 mm großen, 4-6 mm dicken PLA/PETG-Platten** habe ich **keine einzige belastbare Messzahl** gefunden (nur Foren-Anekdoten, Simulationen an anderen Geometrien und ein Extrem-Experiment mit 0,4 mm dünner Probe). Die Auslegung muss daher auf einem **eigenen Testdruck mit Messuhr** beruhen. Kaufbare Referenzwerte (optische Tische) und eine Fehlerformel für die Kamera-Ebenheit sind unten.

---

## 1. Verzug (Warping) großer flacher PLA/PETG-Platten: wie flach wird eine 225 x 225 x 4-6 mm Platte real?

### Takeaway
Es gibt keine publizierten Messwerte für genau diese Geometrie. Belegt ist nur: (a) Bambu-Foren-Anwender sehen bei großen flachen PLA- und PETG-Teilen (290 x 226 mm, 3 mm bzw. 1,5 mm dick) eine sichtbare Wölbung in der Mitte, ohne mm-Angabe; dünner machte es besser, aber nicht weg. (b) Ein 2025er FE-Paper zeigt am Extremfall (0,4 mm dünn, 178 mm lang, ohne Haftmittel) 6,82 mm Randhochzug, also Verzug ist stark dickenabhängig. Für eine 6-mm-Platte ist deutlich weniger zu erwarten, die Größenordnung (zehntel Millimeter?) ist **nicht belegt**.

### Cited Findings
- Bambu-Forum, H2-Serie/H2D, 290 x 226 mm Teile-Tablett, Boden zunächst 3 mm: Wölbung in der Mitte bei PETG; Boden auf 1,5 mm reduzieren "made a difference", Verzug blieb aber. Derselbe Druck in PLA zeigte die gleiche Wölbung (Problem ist nicht PETG-spezifisch). Beim Erwärmen bog sich das Teil in die Gegenrichtung und kehrte beim Abkühlen in die gewölbte Form zurück. Messung nur mit 9"-Messschieber als Lineal, **kein mm-Wert** angegeben. Gegenmaßnahmen aus der Diskussion: Kammer 40-42 °C für PET/PETG, Abluft 10 %, Bett neu justieren (das half nur teilweise), PETG-CF/GF (ungetestet). — [Bambu Forum](https://forum.bambulab.com/t/large-flat-print-warping-in-the-middle-petg/187454)
- Dasselbe Forum, Sammelthread "Large prints say goodbye to warping" (Community-Rezepte, alle qualitativ, **keine Ebenheitsmessung**): Bett +5-10 °C bei Textured PEI; Kammer ca. 30-35 °C für PLA ("pretty good"), darüber Heat-Creep-Risiko; Bodenkante 0,4-0,6 mm anfasen gegen Abheben; manuelle Brim 0,4 mm dick; Schachbrett-Rillen im Boden 1 mm breit/tief im Abstand 30-80 mm; Gyroid-Infill ≥10 %. — [Bambu Forum](https://forum.bambulab.com/t/large-prints-say-goodbye-to-warping/240898)
- FE-Simulation plus Messung (Materials 2025, 18, 4537, TU Vilnius), PLA: Probe 178,56 mm lang, nur 0,4 mm dick (2 Lagen à 0,2 mm), auf glatter doppelseitiger PEI-Stahlplatte **ohne Haftmittel** gedruckt, Düse 210 °C, 30 mm/s, Bett 60 °C, offene Kammer, nach Abkühlen auf Bett 25 °C durch Biegen der Stahlplatte abgelöst. **Gemessene maximale vertikale Verschiebung 6,82 mm**; Simulation weicht im Mittel ca. 10,6 % ab. Eigenspannungen entstehen beim Abkühlen (Kontraktion gegen das fixierte Bett) und entladen sich beim Ablösen, Verzug "vorwiegend an den Rändern". +20 K Düsentemperatur (200 → 220 °C) erhöhte die max. Verschiebung um 6,7 %. Achtung: absichtlicher Worst-Case (dünn, ohne Haftung), **nicht auf 6 mm übertragbar**. — [MDPI Materials 2025](https://mdpi-res.com/d_attachment/materials/materials-18-04537/article_deploy/materials-18-04537.pdf)
- Mechanismus: Kontraktion jeder Lage summiert sich über die Länge; lange breite Teile heben an den Rändern ab; Abhilfe bei Konstruktion: lange Läufe unterteilen. (Nur qualitativ, keine Messwerte.) — [Hackaday 2024](https://hackaday.com/2024/10/14/what-actually-causes-warping-in-3d-prints)
- Prusa (offiziell): Eckenabheben bei großen Teilen vor allem bei Hochtemperaturmaterialien (PC Blend, ASA, ABS). Bei PLA/PETG sei Kühlung der Hebel; Einhausung für PLA/PETG kann kontraproduktiv sein, weil diese Materialien viel Kühlung brauchen. — [Prusa Knowledge Base](https://help.prusa3d.com/en/article/warping_2011/)
- Hubs: ABS warpt mehr als PLA (höhere Drucktemperatur); 45°-Fase oder Radius an Kanten, die das Druckbett berühren, reduziert Warping und Elefantenfuß. — [Hubs FDM Design Guide](https://www.hubs.com/knowledge-base/how-design-parts-fdm-3d-printing/)
- Armillotta/Bellotti/Cavallaro (Politecnico di Milano, RCIM 2018): analytisches Warpage-Modell und Experimente an dünnen Rechteckplatten aus ABS auf Industriemaschine; Verallgemeinerung auf PLA und Low-End-Drucker ausdrücklich als offen genannt. Befund laut Suchzusammenfassung: Dicke zu erhöhen macht das Teil widerstandsfähiger gegen Verzug, die Querabmessung hat wenig Einfluss. Plattenlängen 60-140 mm (also 225 mm außerhalb des Testbereichs). **Volltext war nicht abrufbar, Zahlen unverifiziert.** — [Politecnico di Milano Repository](https://re.public.polimi.it/handle/11311/1048317) und Zusammenfassung über [Brunel BURA](https://bura.brunel.ac.uk/handle/2438/25747)
- Es existieren druckbare ChArUco-Boards (MakerWorld), deren Autor rät: erst vollständig abkühlen lassen, dann ablösen (bei warmer Entnahme biegt sich die breite Platte); vor Nutzung Quadrate mit Messschieber nachmessen. Reine Anwender-Hinweise, keine Messdaten. — [MakerWorld ChArUco Board](https://makerworld.com/models/2960393) (nur über Suchergebnis zitierbar, Seite selbst war nicht abrufbar)
- Gridfinity-Generatoren raten ebenfalls, Kacheln erst nach Abkühlung zu entnehmen, damit sie flach bleiben. — [MakerWorld Spacerless Gridfinity Baseplate Generator](https://makerworld.com/en/models/2213671-spacerless-gridfinity-baseplate-generator) (Suchergebnis-Snippet)
- Einfluss von Rippen/Gitterstruktur/Infill/Brim/Bettmaterial: nur qualitative Foren-Aussagen (siehe oben: Brim und Mouse Ears als häufigste Abhilfe, Bett +5 °C hilft begrenzt und kann die Mitte anheben, "Gridbase" als Design-Idee). — [Prusa Forum Thread](https://forum.prusa3d.com/forum/english-forum-original-prusa-i3-mk4s-how-do-i-print-this/print-warping-large-flat-surface-pla-petg), zusammengefasst über Suchergebnis

### Inferences
- (Folgerung aus den Quellen) Je dicker und je kürzer, desto weniger Verzug; 6 mm ist vermutlich deutlich günstiger als die 1,5-3 mm der Foren-Beispiele, aber ob 0,1 oder 0,5 mm Bogen bleiben, ist nicht belegt. Konservative Annahme für die Verbinderauslegung: **Bogen bis ca. 0,5 mm pro 225-mm-Kachel möglich** (Annahme, nicht gemessen).
- Die Wölbung ist in beiden Foren-Beispielen eine Mittelwölbung (Mitte weg vom Bett bzw. Platte "bowl-förmig"); Abkühlung auf Raumtemperatur auf dem Bett (Bett aus, Platte erst entnehmen wenn kalt) ist die einzige durchgängig von mehreren Quellen genannte Maßnahme.
- Ein Raster aus vielen kleinen Kacheln macht die Verzugsamplitude pro Kachel unabhängig von der Gesamtgröße (Hackaday: Teilen reduziert aufsummierte Kontraktion). Aber: jede Kachelwölbung wird zu einer Sägezahn-Höhenabweichung über das Gesamtraster, die der Verbinder nicht wegbügeln kann, wenn er nur seitlich führt.

### Gaps
- Keine publizierte Messung der Durchbiegung (mm) für 225 mm x 4-6 mm PLA/PETG-Platten bei verschiedenen Rippen/Infill/Brim/Bettvarianten gefunden. CNC-Kitchen-Tests zu Verzug wurden per Suche nicht gefunden.
- Einfluss von Hohlrippen/Rückseitenrippen/Gitterstruktur auf Ebenheit: nur Anekdoten, keine Zahlen.
- Armillotta-Volltext (Zahlenwerte, Formel) nicht lesbar; Prusa-Forenthreads nicht im Volltext geprüft.
- Aufgabenspezifisch: Verhalten auf Bambu H2C/X1C/P1S (Bett-Ebenheit des Druckers selbst; ein Forenthread nennt "seriously bowed build surfaces on both my X1C", [Bambu Forum](https://forum.bambulab.com/t/seriously-bowed-build-surfaces-on-both-my-x1c-is-there-a-fix/60315), nur in Suchliste, nicht gelesen) nicht quantifiziert.

---

## 2. Maßabweichung, Schrumpf, Wiederholgenauigkeit (Bambu, 225 mm); Skalierungs- und Elefantenfuß-Kompensation

### Takeaway
Der einzige harte Messwert stammt von kleinen Teilen (5-25 mm) auf einer X1C mit PLA Basic: konstant ca. -0,12 mm in XY, Streuung ca. 0,03-0,04 mm, nach Kalibrierung (Offset +0,05 mm/Seite, globaler XY-Maßstab ca. +0,09 %) IT7-tauglich. Für 225 mm gibt es keine publizierte Messung; Foren nennen PLA-Schrumpf 0,3-0,5 % bzw. Skalierung 100,2 % (PLA), was auf 225 mm 0,5-1,1 mm wären. Typische FDM-Genauigkeit unkompensiert: ±0,1-0,3 mm.

### Cited Findings
- Studie euspen ICE 2026 (Byczuk/Rucki et al., Vilnius Tech/Radom): Bambu Lab X1 Carbon, PLA Basic, 0,4-mm-Düse, 0,2 mm Lage, Gehäuse geschlossen; dünnwandige Ringe 5/10/15/20/25 mm, je 100 Stück; CMM-Verifikation (Messunsicherheit U95 0,0017 mm), Messschieber U95 0,014 mm. Ohne Kompensation: alle XY-Maße **systematisch ca. 0,12 mm zu klein**, Streuung (Std) ca. 0,03-0,04 mm; Z-Höhe ca. +0,05 mm zu groß; dünne Wand 0,75-0,78 statt 0,8 mm. Iteration 1: horizontaler Expansions-Offset +0,064 mm/Seite beseitigte die Systematik, aber kleine Features überschossen (+0,016 bis +0,025 mm), nur ca. 30 % der 25-mm-Teile erreichten IT7. Iteration 2: Offset +0,05 mm/Seite, **globaler XY-Maßstab ca. +0,09 %** (per Firmware steps/mm oder Slicer), Z ca. -1 %: Mittelabweichung < 0,0003 mm, Std 1-4 µm, alle CMM-Proben innerhalb IT7. — [euspen ICE26126](https://www.euspen.eu/knowledge-base/ICE26126.pdf)
- Dieselbe Quelle: typische Grundgenauigkeit unkompensierter Desktop-FDM-Teile ±0,1-0,3 mm (IT11-IT14), Verweis auf Grgić et al. 2023 (Processes 11(10) 2810). Wichtig: Streuung war nach Kalibrierung klein, **Wiederholgenauigkeit identischer Teile ist besser als die Absolutgenauigkeit**. Einzeln gedruckte Teile (ohne thermische Wechselwirkung mit anderen Teilen auf dem Bett), also Aussage gilt für Einzelteil-Drucke. — [euspen ICE26126](https://www.euspen.eu/knowledge-base/ICE26126.pdf)
- Bambu-Forum X1C: Löcher/Konturen bei XY-Kompensation 0 mm um 0,15-0,2 mm zu klein; Außen 0,16 mm zu klein bei Vasenmodus; Schrumpf ca. 0,2 % passe zu den meisten Filamenten; Nutzer finden 0,1 mm Abweichung "normal für FDM", 0,15 mm "pretty good", besser als 0,03 mm unrealistisch bei 0,4-mm-Düse. Anekdotisch, Forum. Rat dort: Schrumpf je Filament messen, Datenblatt-Kompensation für große Teile. — [Bambu Forum](https://forum.bambulab.com/t/dimensionally-inaccurate-parts-being-produced-by-x1c/47984)
- Aus Suchergebnissen (Foren, anekdotisch): PLA-Skalierung X/Y 100,2 % bzw. ABS 100,5 %; typischer PLA-Schrumpf laut Bambu-Forum-Anleitung 0,3-0,5 %; ein X1C-Nutzer maß 110,00 ± 0,01 mm bei Soll 110 mm ohne Skalierung; andere maßen 0,5 % zu klein. Die Streuung zwischen Nutzern ist groß. — [Bambu Forum X1C-Thread](https://forum.bambulab.com/t/dimensionally-inaccurate-parts-being-produced-by-x1c/47984?page=5) (Suchergebnis-Zusammenfassung, Seite nicht im Volltext gelesen)
- Der Slicer wendet Schrumpfkompensation je Filament automatisch an (OrcaSlicer) bzw. man nutzt das Skalierungswerkzeug; Schrumpfkompensation skaliert das ganze Modell. — [Bambu Forum](https://forum.bambulab.com/t/dimensionally-inaccurate-parts-being-produced-by-x1c/47984?page=9) (Suchergebnis-Zusammenfassung)
- Elefantenfuß-Kompensation: Bambu Studio, Process > Quality > "Elephant foot compensation" verkleinert die erste Lage; ist der Wert zu hoch, kann die Brim das Teil nicht mehr berühren. Richtwert Dritter: 0,1-0,2 mm; MakerWorld-Testset deckt 0,05-0,3 mm ab. Wiki nennt keinen Standardwert in den Suchtreffern. — [Bambu Wiki Elephant Foot](https://wiki.bambulab.com/en/software/bambu-studio/parameter/elephant-foot)
- Hubs: Löcher drucken zu klein (kein Zahlenwert); für kritische Durchmesser unterdimensionieren und nachbohren; Pins < 5 mm Durchmesser können schwach sein oder nicht drucken. — [Hubs FDM Design Guide](https://www.hubs.com/knowledge-base/how-design-parts-fdm-3d-printing/)
- Zum Vergleich Drittquellen für Fertigungstoleranzen (unterschiedliche Zahlen, nicht prüfbar auf Originalseite): Wevolver ±0,5 % (min. ±0,5 mm) vs. VoxelMatters unter Berufung auf 3D Hubs ±0,15 % mit Untergrenze ±0,2 mm. Widerspruch, daher nicht verwenden. — [Wevolver](https://www.wevolver.com/article/fdm-3d-printing-design-tips-best-practices-and-techniques-for-stronger-prints), [VoxelMatters](https://www.voxelmatters.com/quick-guide-dimensional-accuracy-3d-printing/)

### Inferences
- Eigene Abschätzung: Ein unkorrigierter globaler Maßstabsfehler von nur 0,09 % ergibt 0,20 mm auf 225 mm Kachel und, falls alle Kacheln gleich zu groß/klein sind und Kante an Kante laufen, **1,14 mm kumuliert auf 1264 mm**. Bei 0,3-0,5 % (Foren-Schrumpf) wären es 0,68-1,12 mm je Kachel bzw. 3,8-6,3 mm kumuliert. Daraus: Der Kachel-Rastermaß-Fehler (Pitch) muss pro Material/Filament/Drucker gemessen und über Skalierung korrigiert werden, und das Raster darf **nicht** durch Aneinanderkleben der Kachelkanten definiert werden, sondern durch Stifte/Anschläge mit festem Abstand.
- Die gute Wiederholgenauigkeit (Std 0,03-0,04 mm bei kleinen Teilen) spricht dafür, dass einmal gemessene Korrekturen für gleichartige Kacheln gelten; für 225-mm-Teile ist das unbelegt (Verzug und Haftung können hinzukommen).
- Elefantenfuß verändert die Unterkante (erste Lage steht über), daher Kontaktflächen/Anschläge für Seitenverbinder nicht in die erste Lagehöhe legen oder Fase/Aussparung vorsehen.

### Gaps
- Keine publizierte Messung von 225-mm-Teilen auf X1C/P1S/H2C (Maßabweichung, Wiederholgenauigkeit zwischen Drucken/Maschinen). Die euspen-Studie deckt nur 5-25 mm ab.
- Kein belastbarer Quellenwert für Bambu-PETG-Schrumpf in XY.
- Unterschied X1C vs P1S vs H2C nicht gefunden.

---

## 3. Lagetreue Kachelreihen: Passstifte, Nut/Feder, Anschläge, Beispiele (Gridfinity, Multiboard, optische Tische, Puzzle-Systeme)

### Takeaway
Etablierte gedruckte Kachelsysteme fixieren die Lage der Nachbarn mit **diskreten Passelementen** (Filamentstifte in konischen Löchern, M3-Schrauben mit Mutter, Rast-Latches), nicht mit Kantenkontakt. Zahlen zur kumulierten Lagegenauigkeit über mehrere Kacheln fehlen in allen gefundenen Quellen. Kaufbare optische Tische als Maßstab für "ebene, rasterfeste" Platten: Ebenheit ±0,10 bis ±0,2 mm über 0,3 bis 1 m² bei 25-mm-Raster.

### Cited Findings
- Gridfinity-Spezifikation: Rasterzelle 42 x 42 mm; zwischen Bin und Baseplate-Zelle sind 0,25 mm Spiel je Seite vorgesehen (Passung Bin/Platte, nicht Kachel/Kachel). — [Printables Gridfinity Specification](https://www.printables.com/model/417152-gridfinity-specification) (Suchergebnis-Snippet; Seite selbst nicht abrufbar)
- Spacerless Gridfinity Baseplate Generator (MakerWorld): teilt große Platten in bettgroße Kacheln und richtet sie mit **Filamentstiften in konischen Bohrungen** aus; Bohrung außen 2,25 mm, Ende 1,75 mm als beste Werte aus Tests; Stiftlänge ca. 20-24 mm für PLA, etwas länger für PETG. Kacheln erst nach Abkühlung vom Bett nehmen. Lizenz schränkt Weitergabe/kommerzielle Nutzung ein. — [MakerWorld Spacerless Generator](https://makerworld.com/en/models/2213671-spacerless-gridfinity-baseplate-generator) (Suchergebnis-Snippet; Seite selbst per Fetch 403)
- Gridfinity Modular Baseplates: Kacheln werden mit M3x8-Schraube und M3-Mutter verbunden; ein Kommentar berichtet, gedruckte Plastikstifte als Ersatz "bow when you screw 2 of them together" (verbiegen sich), ein anderer fand ein Testpaar gut. Anekdotisch. — [MakerWorld Gridfinity Modular Baseplates](https://makerworld.com/ja/models/25571-gridfinity-modular-baseplates) (Suchergebnis-Snippet)
- CLICKbase (Printables): magnetfreie, einrastende Gridfinity-Baseplate mit bündigen Kanten, leicht erweiterbar, "very rigid" (laut Titel). Details nicht abrufbar. — [Printables CLICKbase](https://www.printables.com/model/982173-clickbase-a-no-magnet-latching-gridfinity-baseplat)
- Multiboard: Kacheln mit 25-mm-Raster der Multiholes (Gewinde für Big-Thread-Bolts); Zusammenbau teils mit Kopfschrauben; ohne Doppel-/Vierfach-Halter sei das Ausrichten schwierig, Alignment-Jigs und Tile-Holder-Tools existieren. Nur Community-Seiten, keine Herstellerdokumentation und keine Toleranzzahlen. — [Printables Multiboard Alignment Jig](https://www.printables.com/model/797768-multiboard-alignment-jig) (Suchergebnis-Snippet)
- Optische Tische (kaufbare Referenz): Newport Leichtbau-Breadboard: Ebenheit **±0,2 mm über jedes 600-mm-Quadrat**, 25-mm-Lochraster (M-Version), 58 mm dick, Decklage 1,6 mm Stahl; Lochpositions-Toleranz nicht angegeben. — [Newport](https://www.newport.com/p/lightweight-optical-breadboards/lightweight-extruded-core-optical-breadboards/)
- Thorlabs (Suchtreffer, Katalogseiten teils veraltet): Aluminium-Breadboards 25 mm Raster mit ±0,15 mm über jede 0,3 m²; 60-mm-Typ ±0,1 mm über jeden 1 m²; Performance-Serie ±0,10 mm. Lochpositionstoleranz nicht genannt. — [Thorlabs Katalog](https://www.thorlabs.com/catalogpages/v20/9.pdf) (Seite selbst per Fetch leer; Werte aus Suchzusammenfassung, unverifiziert)
- Hubs/Stanford u. a.: große Flächen in kleinere Teile teilen und Kanten anfasen (nur Designempfehlungen). — [Univ. Melbourne Fablab Warping](https://ms-kb.msd.unimelb.edu.au/next-lab/3d-printing/key-techniques/warping)
- Umich-Tipp für große flache Teile: Unterseite im Raster abgesetzt (0,2 mm Absatz = eine Lagenhöhe, 15-mm-Haftkreise mit 10 mm Abstand), damit nur punktuell Kontakt zum Druckbett besteht. Eine konkrete Druckvariante gegen Verzug und Elefantenfuß, ohne Messwerte. — [UMich Lab Notes](https://blogs.lib.umich.edu/lab-notes/tips-3d-printing-large-flat-area)

### Inferences
- Eigene Folgerung (nicht quellenbelegt): Wenn jede Kachel direkt an ein **gemeinsames Master-Referenzsystem** (zwei zueinander rechtwinklige Anschlagkanten bzw. Stiftraster auf der Tischplatte) geführt wird, addieren sich Maßfehler der Kacheln nicht auf; werden Kachel-zu-Kachel-Stifte hintereinander gesetzt, addiert sich das Spiel pro Fuge. Beispiel (Eigene Abschätzung): Spiel c je Fuge 0,1 / 0,2 mm, 4-5 Fugen in der langen Richtung (1264 / 225 ≈ 5,6 Kacheln, 900 / 225 = 4,0 Kacheln): Worst-Case 0,4-0,5 mm bzw. 0,8-1,0 mm, RMS ca. 0,2 bzw. 0,4 mm.
- Als Zielwert für "ebenes, rasterfestes" Tischmodul bieten sich die käuflichen Referenzen an: ±0,2 mm über 600 mm (Newport) bis ±0,1 mm über 1 m² (Thorlabs). Das ist für gedruckte 6-mm-Kacheln voraussichtlich nur mit Kompromissen (Auflage auf ebener Tischplatte, nicht freitragend) zu erreichen.
- Für Filamentstifte (Gridfinity-Erfahrung): konische Löcher (2,25 mm → 1,75 mm) sind eine bereits erprobte FDM-Lösung für selbstzentrierende, spielarme Stifte; Plastikstift-Verbinder, die auf Biegung beansprucht werden, verbiegen sich (Kommentar).

### Gaps
- Keine Quelle mit gemessener Lagegenauigkeit über mehrere gedruckte Kacheln (z. B. Gridfinity-Baseplate 5x5 Kacheln gemessen mit Lehre).
- Keine Herstellerdokumentation zu Multiboard-Toleranzen; Sysbox, T-Slot-Tische und Lasercut-Puzzle-Systeme wurden nicht gefunden/nicht recherchiert (nur Suchtreffer zu Gridfinity/Multiboard).
- Lochpositionstoleranz kaufbarer Breadboards nicht genannt; Thorlabs-Zahlen nur aus Suchzusammenfassung.

---

## 4. Was verlangt ChArUco/OpenCV von der Ebenheit? Positionsfehler durch Höhenabweichung bei 1 m Abstand

### Takeaway
Weder OpenCV noch Imatest nennen in den gefundenen Texten eine mm-Toleranz; Flachheit wird vorausgesetzt. Die Literatur bestätigt aber, dass Nichtplanarität und Druckfehler des Targets systematische Kalibrierfehler erzeugen. Quantitativ lässt sich der Effekt geometrisch abschätzen: Positionsfehler ≈ Höhenabweichung x tan(Sehstrahlwinkel). Bei 1 m Abstand und 1264 x 900 mm Board ist das **0,63 bis 0,78 x dz am Rand/Ecke**.

### Cited Findings
- OpenCV-Dokumentation: ChArUco-Ecken sind für Kalibrierung sehr empfohlen, da deutlich genauer als Marker-Ecken; das Muster wird als flaches Druckmuster beschrieben, keine Toleranzangabe zu Verzug. — [OpenCV Tutorial Calibration with ArUco and ChArUco](https://docs.opencv.org/4.x/da/d13/tutorial_aruco_calibration.html)
- OpenCV-Forum: bei bereits vertrauenswürdigen Intrinsics ist ein nichtplanares Board für reine Extrinsik weniger kritisch; ChArUco-Innenecken haben besseres Subpixel-Verhalten (bis ca. 10x laut Forenbeitrag). — [OpenCV Forum](https://forum.opencv.org/t/non-planar-camera-calibration-returns-system-error/1323) (Suchergebnis-Zusammenfassung)
- Albarelli/Rodolà/Torsello (BMVC 2010): Der Autor Douxchamps erklärt, dass Realtests ca. eine Größenordnung größere Fehler zeigen als Synthetik, zum Teil mit Nichtplanarität des Targets. Die Autoren selbst bauten ein Target, indem sie Schachbrett auf dehnungsarmem Plotterpapier auf 6 mm Floatglas klebten, und fanden trotzdem **systematische, nicht mittelwertfreie Reprojektionsfehler**; sie führen das auf Druckfehler des Musters (nicht auf Nichtplanarität) zurück und schlagen eine iterative Korrektur des Target-Modells vor. Ein Folge-Paper betrachtet Skalen- und Seitenverhältnisfehler (Strobl) als einfachere Modelle. — [BMVA BMVC 2010 Abstract](https://bmva-archive.org.uk/bmvc/2010/conference/paper16/abstract16.pdf)
- Dynamische Target-Verformung (arXiv 2110.07322): gemessene maximale Auslenkung aus der Ebene: 1 m x 2 m x 4 cm Styropor-Verbund 2,6 ± 1,2 mm; 1 m x 1 m x 0,6 cm Alu-PE-Verbund 1,7 ± 2,4 mm; 60 x 42 cm x 7 mm Papier auf Karton 3,0 ± 2,1 mm; 37,5 x 25 cm x 2,5 mm Alu-PE-Verbund 0,19 ± 0,57 mm. Modellierung der Verformung senkte den Loop-Closure-RMSE (SfM) z. B. von 16,1 auf 1,5 px (T1) bzw. von 248,7 auf 8,0 px (T3). Kameraabstand nicht angegeben. Das zeigt, in welchem Bereich handelsübliche "ebene" Tafeln liegen (mehrere Zehntel bis einige mm). — [arXiv 2110.07322](https://ar5iv.labs.arxiv.org/html/2110.07322)
- Imatest betont, Flachheit des Targets zu halten und zu prüfen: gebogene Targets erzeugen einen subtilen Bias. (Aus Suchergebnis; die Imatest-Seite war per Fetch nicht abrufbar.) — [Imatest Supported Targets](https://www.imatest.com/docs/geometric-calibration/supported-targets)
- Hersteller-Tipp Move.ai: Board muss "perfectly flat" bleiben, Biegung/Verzug senkt Genauigkeit; Empfehlung: Aufziehen auf Alu-Wabenplatte statt auf das Substrat zu verlassen (Suchergebnis, Seite selbst nicht gelesen). — [Move.ai Checkerboard](https://docs.move.ai/knowledge/-preparing-the-checkerboard)
- Nichtplanarität "on the order of 10^-4 m" (0,1 mm) einer Kalibrierplatte als Grund für große systematische Restfehler und Verbesserung nach Nachmessung der Plattengeometrie: so in einer Suchzusammenfassung zu arXiv 2107.13484 (Hagemann et al., "Inferring bias and uncertainty in camera calibration"); **Volltext war zu groß, die Aussage ist nicht im Original verifiziert**. — [arXiv 2107.13484](https://arxiv.org/abs/2107.13484)
- Druckbare ChArUco-Boards: Autor-Hinweise, auf 100 % Skalierung drucken und Quadrate nachmessen (Soll z. B. 18,0 mm), sonst Drucker nachtunen oder die Quadratgröße in der Kalibrierkonfiguration ändern. — [MakerWorld ChArUco Board](https://makerworld.com/models/2960393) (Suchergebnis-Snippet)

### Inferences (Eigene Abschätzung, mathematisch, nicht quellenbelegt)
Annahmen: Kamera blickt senkrecht auf die Plattenmitte, Abstand D = 1000 mm, Board 1264 x 900 mm, Hauptpunkt in Boardmitte; ein Punkt liegt um dz aus der Ebene. Ein Sehstrahl unter dem Winkel θ zur Boardnormalen verschiebt den scheinbaren Ort in der Ebene um

**e = dz · tan θ = dz · r / D**, mit r = Abstand des Punkts vom Hauptpunkt.

| Stelle | r [mm] | tan θ | θ | e bei dz = 0,25 mm | dz = 0,5 mm | dz = 1 mm |
|---|---|---|---|---|---|---|
| Mitte lange Kante | 632 | 0,632 | 32,3° | 0,16 mm | 0,32 mm | 0,63 mm |
| Mitte kurze Kante | 450 | 0,450 | 24,2° | 0,11 mm | 0,23 mm | 0,45 mm |
| Ecke | 776 | 0,776 | 37,8° | 0,19 mm | 0,39 mm | 0,78 mm |

- Zulässiges dz für Ziel-Lagefehler e in der Ecke: e ≤ 0,1 mm → dz ≤ 0,13 mm; e ≤ 0,2 mm → dz ≤ 0,26 mm; e ≤ 0,5 mm → dz ≤ 0,64 mm.
- Pixelmaßstab bei ca. 1400 mm Bildfeld: 4000 px → 0,35 mm/px; 6000 px → 0,23 mm/px; 8000 px → 0,18 mm/px. Ein dz = 0,5 mm gibt in der Ecke 0,39 mm, also ca. 1,1 px bei 0,35 mm/px, und damit mehr als die typische ChArUco-Subpixel-Genauigkeit (Annahme ca. 0,1-0,3 px, nicht aus einer Quelle gemessen).
- Abweichungen ändern sich zwischen Kacheln (Sägezahn: jede Kachel hat Bogen h) und sind nicht auf eine Ebene "weg-fitbar". Nur der Anteil, der in der Best-Fit-Ebene (Pose) steckt, wird absorbiert; Bogen und Stufen an Fugen wirken als Restfehler. Das gilt auch für Intrinsik-Kalibrierung: Nichtplanare Punkte verformen die geschätzte Verzeichnung, besonders bei schrägen Ansichten.
- Mit der Faustregel e ≈ 0,78 · dz: Gesamt-Ebenheitsbudget von **±0,25 mm** wäre für Lagefehler ≲ 0,2 mm in der Ecke bei 1 m Abstand ausreichend; **±0,1 mm** wäre bereits Optischer-Tisch-Niveau (Thorlabs) und für gedruckte 6-mm-Kacheln ohne Nachbearbeitung unrealistisch. Quadratgröße 25 mm: 1 % Skalenfehler = 0,25 mm pro Quadrat; die Skala lässt sich durch Messen und Nachtragen der Ist-Quadratgröße kompensieren.
- Falls die Kamera schräg oder weiter weg steht, ändert sich r/D entsprechend; bei größerem Abstand (z. B. 2 m) halbiert sich der Faktor.
- Wichtig: Wenn Ebenheitsfehler nur die Pose-Schätzung des Boards (Extrinsik) betreffen und die Kameraintrinsik anderswo kalibriert ist, ist ein nichtplanares Board weniger kritisch (OpenCV-Forum), solange die Abweichung bekannt (gemessen) ist und in das Modell kommt. Das ist eine Option: Ist-Geometrie der Tafel mit Messuhr erfassen.

### Gaps
- Keine belastbare, zitierte Toleranz (mm) für Ebenheit eines ChArUco-Boards; OpenCV, Imatest, MathWorks nennen keine.
- Hagemann et al. 10^-4 m: nicht im Original verifiziert.
- Subpixel-Genauigkeit von ChArUco-Ecken (px) nicht belegt.

---

## 5. Steifigkeit der Verbinder: nebeneinanderliegende 6-mm-Platten kippen nicht gegeneinander unter Last

### Takeaway
Es gibt keine gefundene Quelle zu Verbinderstifigkeit für gedruckte Plattenraster. Materialkennwerte sind belegt (Bambu-Datenblätter); alles Weitere ist eigene Balkenrechnung. Ergebnis der Abschätzung: Die elastische Biegung einer Zunge/Feder ist bei kurzer freier Länge klein (hundertstel mm), dominiert wird der Höhenversatz aber voraussichtlich vom **Spiel im Fügespalt** (Druck-Toleranzen 0,1-0,2 mm), nicht von der Biegesteifigkeit.

### Cited Findings
- Bambu PLA Basic (Datenblatt): Biegemodul (ISO 178) 2750 ± 60 MPa in XY, 2370 ± 50 MPa in Z; Zug-E-Modul laut Kopie bei additive-x: 2680 ± 130 MPa (XY), 2160 ± 90 MPa (Z), Zugfestigkeit 39 ± 2 MPa (XY). — [Bambu PLA Basic TDS](https://cdn.shopify.com/s/files/1/0380/5149/files/Bambu_PLA_Basic_Technical_Data_Sheet.pdf), [additive-x Kopie](https://www.additive-x.com/shop/mpattachments/file/viewonline/id/494/product_id/2236)
- Bambu PETG Basic (V2.0, Kopie): Zug-E-Modul 1460 ± 190 MPa (XY), 1120 ± 130 MPa (Z), ISO 527. Bambu-Biegemodul für PETG Basic nicht gefunden (eSUN PETG Basic, anderer Hersteller: ca. 2637 MPa Biegemodul XY). — [additive-x Kopie](https://www.additive-x.com/shop/mpattachments/file/viewonline/id/580/product_id/2330), [eSUN TDS](https://www.esun3d.com/uploads/PETG-Basic-TDS21.pdf)
- Gridfinity-Modular-Baseplates-Kommentar: gedruckte Plastikstifte verbogen beim Verschrauben zweier Kacheln; M3-Schraube + Mutter ist dort die Standardlösung. — [MakerWorld Gridfinity Modular Baseplates](https://makerworld.com/ja/models/25571-gridfinity-modular-baseplates) (Suchergebnis-Snippet)
- Optischer Tisch Newport: Deckschicht 1,6 mm Stahl mit Aluminium-Kern, 58 mm Dicke, für Ebenheit ±0,2 mm/600 mm: verdeutlicht, dass die Steifigkeit eines Referenztischs durch Dicke (Kern) kommt, nicht durch die Deckplatte. — [Newport](https://www.newport.com/p/lightweight-optical-breadboards/lightweight-extruded-core-optical-breadboards/)

### Inferences (Eigene Abschätzung, Balkenmodell, nicht quellenbelegt)
Modell: Die Feder/Zunge des Verbinders (Dicke t, Breite b entlang der Fuge, freie Länge L über dem Spalt) wird als Kragbalken mit der Last P an der Spitze modelliert; Höhenversatz an der Fuge δ = P · L³ / (3 · E · I), I = b · t³ / 12. Rechnung mit E = 2750 MPa (PLA, Biegemodul XY; Z-Richtung 2370) und 1460 MPa (PETG, Zug-E-Modul als Näherung), b = 30 mm, P = 20 N (ca. 2 kg Gewichtskraft auf der Fuge):

| t [mm] | L [mm] | δ PLA [mm] | δ PETG [mm] |
|---|---|---|---|
| 3 | 5 | 0,004 | 0,008 |
| 3 | 10 | 0,036 | 0,068 |
| 3 | 20 | 0,287 | 0,541 |
| 4 | 10 | 0,015 | 0,029 |
| 4 | 20 | 0,121 | 0,228 |
| 6 | 10 | 0,004 | 0,008 |
| 6 | 20 | 0,036 | 0,068 |

- Skalierung: δ wächst mit **L³** und fällt mit **t³**: halbe Dicke = 8-fache Durchbiegung, doppelte freie Länge = 8-fache. Die Fugenlücke (Spalt zwischen den Platten) ist die freie Länge, daher Spalt klein halten; Zunge nahe an Plattenmitte/Oberseite oder mehrere Zungen verteilen.
- Plattenbiegesteifigkeit je Breitenelement für 6 mm PLA: D = E t³ / (12 (1-ν²)) mit ν ≈ 0,36 (Annahme) ≈ 5,7 · 10^4 N·mm. Die Gesamtplatte aus 6 x 4 Kacheln hat bei Vollfüllung ca. 8,5 kg, bei 50 % Material ca. 4,2 kg (ρ ≈ 1,24 g/cm³, Annahme), also Eigengewicht nicht zu vernachlässigen, wenn die Fläche frei überspannt (nicht auf Tisch) liegt.
- Wichtigster Entwurfshebel: Ist die Gesamtfläche **vollflächig auf einer ebenen Tischplatte** gestützt, braucht der Verbinder nur Lage (XY) und Anti-Aufklappen (Hochziehen der Kanten) zu sichern, Kippen unter Last wird durch die Auflage verhindert. Freitragende Raster brauchen Verbinderzug-/Biegesteifigkeit nach der obigen Rechnung plus Kriechen (siehe Gaps).
- Faustregel aus der Rechnung: Mindestens zwei Zungen/Stifte pro Fuge im Abstand ≥ 100 mm gegen Verdrehen um die Fugenachse (Kippen), Zungenhöhe t ≥ 3-4 mm und freie Länge L ≤ 10 mm → δ ≲ 0,04 mm bei 20 N. Ob das für die Last "Holzbrett + Hand" reicht, hängt von deren Kraft ab (z. B. Hand 100 N = 5x die Werte der Tabelle).
- Stift/Passung: vertikales Fügespiel (0,1-0,2 mm, da Druckteile Löcher um 0,15-0,2 mm zu klein drucken, siehe Abschnitt 2) addiert sich direkt zum Höhenversatz an der Fuge und überwiegt damit die elastische Verformung.

### Gaps
- Keine Messwerte zu Verbindersteifigkeit gedruckter Kacheln (Fuge unter Last) gefunden.
- Kriechverhalten (PLA unter Dauerlast und Temperatur, z. B. Sonne/Studio-Licht) nicht recherchiert/belegt; PLA ist laut allgemeinem Wissen kriechanfällig, aber ohne zitierte Quelle hier.
- Bambu-PETG-Basic-Biegemodul fehlt; Rechnung nutzt Zug-E-Modul als Näherung. Anisotropie (Z-Richtung schwächer) ist belegt, aber Verbinder-Orientierung im Druck (Lagen quer/längs zur Last) nicht ausgerechnet.
- Rippenhöhe/Plattendicke-Optimum: nicht aus Literatur ableitbar; nur die oben abgeleitete t³/L³-Skalierung.

---

## 6. Ausgeführte Projekte (gedruckte Kalibriertafeln, modulare Bodenplatten für Roboterzellen, Tischauflagen)

### Takeaway
Gefunden wurden ein paar druckbare ChArUco-Boards (MakerWorld), eine Skew-Kalibrierung für 3D-Drucker mit ChArUco (Hackaday) und Gridfinity-/Multiboard-Kachelsysteme. **Keine** gefundene ausgeführte Arbeit zu modularen gedruckten Roboterzellen-Bodenplatten oder großen gedruckten Mehrkachel-Kalibriertafeln mit Ebenheitsmessung.

### Cited Findings
- Hackaday (2025-09-06): ChArUco-Auswertung zur Korrektur von X-Y-Skew von 3D-Druckern (Klipper-Befehle); das Muster wird als PDF gedruckt und auf ein Brett geklebt. Keine Angaben zu Boardgröße, Genauigkeit oder Ebenheit. — [Hackaday](https://hackaday.com/2025/09/06/camera-and-charuco-keep-the-skew-out-of-your-3d-prints)
- MakerWorld: 3D-gedrucktes zweifarbiges ChArUco-Board (Quadrat 18 mm in einem Listing) mit Ebenheits-/Abkühlungshinweisen; ein weiteres Listing mit abnehmbarem Rahmen, das verzogenes Papier nicht ausgleicht und Ist-Flachheit/Marker-Maße vor der Erstkalibrierung zu prüfen rät. — [MakerWorld Modell 2960393](https://makerworld.com/models/2960393), [MakerWorld Modell 3545804](https://makerworld.com/en/models/3545804) (Seiten per Fetch nicht abrufbar, Aussagen aus Suchzusammenfassung)
- Gridfinity-Baseplate-Varianten für Schubladen und Tische (Auto-Split in bettgroße Tiles, Stift-/Schrauben-/Clip-Verbinder) siehe Abschnitt 3 — [MakerWorld Parametric Gridfinity Drawer Baseplate Auto Split](https://makerworld.com/de/models/2246126-parametric-gridfinity-drawer-baseplate-auto-split) (nur Titel im Suchtreffer).
- Patent US 12162218 "Modular expandable 3D printer": Basis-Kacheln werden über Vorsprünge/Aussparungen, Magnete oder Rastverbindungen verbunden (Konzept, kein Messwert). — [USPTO](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12162218)

### Inferences
- Die vorhandenen Kalibriertafel-Beispiele kleben das Muster auf ein steifes Trägermaterial, statt das gedruckte Teil selbst als Ebenheitsreferenz zu nutzen (Hackaday, Move.ai-Rat). Das stützt eine Hybridlösung: Gedruckte Kacheln als Tisch-/Lageraster, Ebenheit der Auflagefläche aus der Tischplatte oder einem dünnen planen Deckblech/Plattenwerkstoff (Eigene Folgerung).

### Gaps
- Keine ausgeführten Projekte mit gedruckten Mehrkachel-Tafeln im Meter-Format und Ebenheitsmessung gefunden.
- Keine Beispiele modularer Bodenplatten für Roboterzellen gefunden (Suche nicht ergiebig; weitere Suche nach "robot cell baseplate" / "Lochraster" nicht durchgeführt).
- Sysbox, T-Slot-Tische, Lasercut-Puzzle-Systeme wurden nicht recherchiert.

---

## Offene Punkte für den Entwurf (Zusammenfassung, ausschließlich aus obigen Befunden)
1. Zuerst **Testdruck einer Kachel** (225 x 225 x 6, Ziel-Filament, Zielprofil) und Messung mit Messuhr/Haarlineal an 9 Punkten (Ecken, Kantenmitten, Mitte), nach Auskühlen auf dem Bett; ebenso Kantenmaß (Rastermaß) mit Messschieber. Das ersetzt die fehlende Literatur.
2. Rastermaß per Skalierung kompensieren (euspen: +0,09 % XY bei der dortigen Maschine/Filament, Foren 0,2-0,5 %) und Lage nicht über Kantenkontakt, sondern über Stifte/Anschlag an einer Referenzkante definieren.
3. Ebenheitsziel aus der Abschätzung: ±0,25 mm gesamt genügt für e ≲ 0,2 mm in der Ecke bei 1 m Abstand; ±0,1 mm ist Optischer-Tisch-Klasse.
4. Fügespalt klein halten, Zungen kurz und dick (δ ~ L³/t³), Fügespiel (0,1-0,2 mm) mit beachten.
