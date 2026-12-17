# Schwalbenschwanz- und Puzzle-Verbindungen für 3D-gedruckte flache Modulplatten (FDM, PLA/PETG, 0,4 mm Düse)

Hinweis zur Quellenlage: Es gibt für diesen Anwendungsfall (flache Platten, koplanar, lagetreu) keine belastbare Primärstudie. Die meisten Zahlen stammen aus Hersteller-/Makerspace-Guides und Hobby-Designs. Quellen, die ich nur über die Zusammenfassung der Suchmaschine gesehen und nicht selbst abgerufen habe, sind mit "(nur Suchtreffer)" markiert. Nicht abrufbar (403/402): Printables (CLICKbase, Clickfinity-Edge), MakerWorld-Toleranztest 132619, Bambu-Wiki Cut Tool, Markforged, All3DP, Springer. Ein CNC-Kitchen-Beitrag zu Schwalbenschwanz/Orientierung wurde nicht gefunden (URL-Versuch lieferte 404).

## 1. Konkrete Masse bewährter Designs: Flankenwinkel, Länge, Breite, Tiefe, Spiel pro Seite

### Takeaway
Belegt sind nur Spielwerte (grob 0,15-0,4 mm, Quellen widersprechen sich teils, oft ist unklar ob pro Seite oder gesamt). Für Flankenwinkel, Länge, Breite und Tiefe von FDM-Schwalbenschwänzen/Butterfly-Keys fand ich keine geprüfte Empfehlung; alle Geometriemaße müssen per Testdruck bestimmt werden.

### Cited Findings
- Make-Magazine-Test: Stratasys uPrint brauchte 0,005 in (0,127 mm) Spiel für Gleitpassung, MakerBot Mini 0,015 in (0,381 mm). Ob pro Seite oder gesamt, ist im Artikel nicht angegeben; Dimensionen oder Winkel für Schwalbenschwänze nennt der Artikel nicht — [Make: Joinery](https://makezine.com/article/digital-fabrication/cad/how-to-digitally-design-joinery-for-better-assembly/)
- Formlabs-Tabelle: Toleranz FDM 0,5 mm, SLA/SLS 0,2 mm, Spritzguss 0,1 mm; FDM brauche das größte Spiel wegen größerer Maßstreuung. Empfohlenes Mindest-Montagespiel 0,4 mm (Features < 20 mm²: 0,2 mm, > 20 mm²: 0,4 mm; Faustregel 0,2 mm für kleine/dünne, bis 0,4 mm für große Teile). Seite ist harzzentriert, kein Schwalbenschwanzwinkel angegeben; ein Beispiel (Bit-Halter) nutzt einen 65°-Ausschnittswinkel, ausdrücklich teilespezifisch — [Formlabs](https://formlabs.com/blog/how-to-3d-print-interlocking-joints/)
- 3Dprinterly (FDM-Guide): Erfahrene starten bei 0,3 mm Spiel, Testbereich 0,2-0,6 mm; Faustregel = doppelte Schichthöhe; Schwalbenschwänze, die sich nicht bewegen müssen, vertragen weniger Spiel als Scharniere; Spiel nach Skalierung des Modells neu prüfen. Kein Winkel genannt — [3Dprinterly](https://3dprinterly.com/how-to-3d-print-connecting-joints-interlocking-parts/)
- Univ. of Florida Makerspace (Prusa MK4/XL): 0,30-0,40 mm für getrennt gedruckte, später montierte Teile; "Standard sliding" (Laschen, Schienen) 0,15-0,20 mm; "loose" 0,20-0,25 mm. Die Seite ist in der Zuordnung widersprüchlich (loose kleiner als sliding), Schwalbenschwänze nicht behandelt — [UF Makerspace](https://makerspace.uflib.ufl.edu/services/3dprocess/recommended-software-for-3d-printing/designing-for-3d-printing-tolerances-on-the-mk4-and-xl/)
- Rahix-Designguide: Schwalbenschwänze seien "in den meisten Orientierungen gut druckbar"; allgemein ca. ±0,1 mm Abweichung je Fläche bei gut kalibriertem Drucker, Spiel solle größer als das Doppelte der Druckertoleranz sein; keine Dovetail-Winkel/Spiele — [rahix.de](https://blog.rahix.de/design-for-3d-printing/)
- QIDI-Blog: 0,20-0,30 mm pro Seite für Gleit-Schwalbenschwänze/Schienen (nur Suchtreffer) — [QIDI](https://qidi3d.com/en-br/blogs/news/how-to-3d-print-interlocking-parts-and-assemblies)
- Prusa-Knowledge-Base: Teile mit Null-Toleranz passen nicht zusammen; Original Prusa sei mindestens auf 0,2 mm genau (nur Suchtreffer; keine Dovetail-Zahlen) — [Prusa KB](https://help.prusa3d.com/en/article/modeling-with-3d-printing-in-mind_164135/)
- Gridfinity-Spezifikation: 0,25 mm Spalt zwischen Bin und Baseplate-Zelle (nur Suchtreffer; betrifft Bin/Baseplate, nicht Plattenverbinder) — [Printables Gridfinity Spec](https://www.printables.com/model/417152-gridfinity-specification)
- GridFlock (GitHub, modulare Baseplates): "Intersection Puzzle" absichtlich stramm ("Mallet/Hammer nötig"), Passung per Parameter 0 (locker) bis 1 (stramm) kalibrierbar, kann Spalte zwischen Segmenten lassen. "Edge Puzzle": größer, passt genauer, mehr Filament, Höhe weiblich einstellbar, männlich kürzer. Keine mm-Toleranzen, Winkel oder Orientierung angegeben — [GridFlock](https://github.com/yawkat/gridflock)
- Bambu Studio hat ein Cut-Tool mit Modus "Dovetail" (Parameter Depth, Width, Flap Angle, Groove Angle, Tolerance); Forenbeitrag nennt Standardtoleranz 0,10 mm (nur Suchtreffer, Nutzererinnerung); ein MakerWorld-Nutzer meldet, die 0,10 mm des Slicers verhielten sich anders als 0,10 mm in CAD (anekdotisch) — [Bambu Wiki Cut Tool](https://wiki.bambulab.com/en/software/bambu-studio/cut-tool), [Bambu Forum Dovetails](https://forum.bambulab.com/t/dovetails-in-bambu-studio/123308)
- Winkel aus der Holzverbindung (kein FDM-Wert): 1:6 (Weichholz), 1:8 (Hartholz) — [Wikipedia Dovetail](https://en.wikipedia.com/wiki/Dovetail)
- Butterfly-Key-Definition: zwei Schwalbenschwänze, am schmalen Hals verbunden, eingesetzt in eine negative Aussparung im Wirtsteil — [Wikiwand Butterfly joint](https://www.wikiwand.com/en/Butterfly_joint). Das Blender-Addon "Dovetail Key" trennt Socket-Spalt und Dovetail-Spiel als zwei Parameter — [Superhive](https://superhivemarket.com/products/dovetail-key?search_id=50824813)
- Studie "Results in Engineering" (Pressebericht): PLA, Prusa MK4, 0,2 mm Schicht, 100 % Infill, 135 Probekörper, Dovetail vs. C- vs. T-Form mit variierten Maßen/Winkeln; beste Verbindung (C-Form, 5 mm Hals) erreicht 7 MPa = ca. 16 % der 44,4 MPa des Vollmaterials; Dovetail-Winkelergebnisse im Bericht nicht aufgeführt — [All3DP](https://all3dp.com/4/ditch-the-glue-researchers-find-c-shaped-joints-outperform-dovetails-in-pla-prints/) (nur Suchtreffer)
- Waikato-Thesis (PLA/TPU-Multimaterial, nicht übertragbar): höchste Zugfestigkeit 11,46 MPa bei 5° Dovetail-Winkel — [Waikato](https://researchcommons.waikato.ac.nz/bitstream/10289/14661/4/thesis.pdf) (nur Suchtreffer)

### Inferences
- Für Spiel < 0,3 mm Lagetreue liegt ein Auslegungsspiel von ca. 0,10-0,20 mm pro Seite (Bambu-Dovetail-Default 0,10, UF "standard sliding" 0,15-0,20, QIDI 0,20-0,30) im belegten Bereich; verlässlich ist nur ein Testcoupon mit gestaffeltem Spiel (z. B. 0,10/0,15/0,20/0,25/0,30) auf dem eigenen Bambu-Drucker, gedruckt mit den Produktionsparametern.
- Ein Flankenwinkel ist nicht belegt; 1:6-1:8 (ca. 9,5°-7,1°) aus der Holzverarbeitung und das 5°-Optimum der Waikato-Arbeit deuten auf flache Winkel (ca. 5-15°) als Startbereich hin. Das ist eine Ableitung, keine bestätigte FDM-Empfehlung.

### Gaps
- Keine getestete Angabe zu Flankenwinkel, Länge, Breite, Tiefe, Halsbreite für FDM-Butterfly-Keys oder Plattenkanten-Nut-Feder gefunden.
- Unklar in fast allen Quellen, ob Spiel pro Seite oder Gesamtspalt gemeint ist.
- Exakte Bambu-Cut-Tool-Defaults (Winkel, Tiefe, Toleranz) nicht verifiziert, Wiki lieferte HTTP 402.
- MakerWorld-Dovetail-Toleranztest (models/132619) und Printables-Modelle (CLICKbase, Clickfinity-Edge) nicht abrufbar.
- Kein Prusa- oder Bambu-Wiki-Artikel mit Dovetail-Zahlen gefunden; CNC-Kitchen-Toleranzaussagen nicht gefunden.

## 2. Orientierung zur Schichtrichtung, Festigkeitseinbuße, Bruchreihenfolge

### Takeaway
Qualitativ gut belegt: Zug quer zu den Schichten (Z) ist die Schwachstelle von FDM, Verbindungen sollten so liegen, dass die Last in der Schichtebene wirkt. Quantitative Zahlen für Schwalbenschwänze/Keys in verschiedenen Lagen (z. B. CNC Kitchen) habe ich nicht gefunden.

### Cited Findings
- Desktop-FDM-Teile sind in Zug entlang Z deutlich anfälliger; ein seitlich liegend gedruckter Snap-Fit hat vorhersagbarere Festigkeit — [Markforged](https://markforged.com/blog/joinery-onyx) (nur Suchtreffer)
- FDM-Teile sind anisotrop, zeigen Schichtlinien und brechen unter Scherung — [Formlabs](https://formlabs.com/blog/how-to-3d-print-interlocking-joints/)
- Verbinder so drucken, dass die Schichten parallel zur Verbindung liegen statt vertikal aufgebaut; für belastete Verbinder 100 % Infill und mindestens 5 mm Dicke in Z für Steifigkeit — [3Dprinterly](https://3dprinterly.com/how-to-3d-print-connecting-joints-interlocking-parts/)
- Dovetail-Zugversuche (PLA, flach, 100 % Infill): die beste Verbindung erreicht ca. 16 % der Festigkeit des Vollmaterials — [All3DP](https://all3dp.com/4/ditch-the-glue-researchers-find-c-shaped-joints-outperform-dovetails-in-pla-prints/) (nur Suchtreffer; Druckorientierung der Probekörper dort nicht verifiziert)
- Eine Dovetail-Modellseite warnt, dass der Männchen-Teil in PLA brechen kann (Kommentar), Materialwahl beachten — [MakerWorld Self-locking Dovetail](https://makerworld.com/de/models/2330757-self-locking-dovetail) (nur Suchtreffer)
- QIDI: PETG sei als Standard besser als PLA, da es nachgibt statt zu brechen (für Snap-Fits genannt) — [QIDI](https://qidi3d.com/en-br/blogs/news/how-to-3d-print-interlocking-parts-and-assemblies) (nur Suchtreffer)
- GridFlock: wo weibliche Verbinder an zwei benachbarten Seiten sitzen, kann die Segmentecke abbrechen; ohne Magnete sind Edge-Connectors "ziemlich labbrig" — [GridFlock](https://github.com/yawkat/gridflock)

### Inferences
- Bei flach liegend gedruckter 6-mm-Platte und flach liegendem Key liegt das Dovetail-Profil in der XY-Ebene. Zug- und Scherlasten beim Auseinanderziehen der Platten wirken dann in der Schichtebene (starke Richtung). Ein stehend gedruckter Key würde an den Schichtgrenzen brechen und sollte vermieden werden.
- Voraussichtlich bricht zuerst der schmale Hals des Keys bzw. der dünne Steg zwischen Nut und Plattenrand; belegt ist das nicht.
- Biegung/Hebeln aus der Ebene (Platte kippt) belastet den Key quer zu den Schichten und ist die kritischere Lastart.

### Gaps
- Keine CNC-Kitchen-Messwerte (Stefan Hermann) zu Dovetail/Butterfly oder zur Orientierungseinbuße gefunden. Allgemeine Orientierungsstudien (PETG/PLA, Prozentwerte) tauchten in der Suche ohne eindeutig zuordenbare Einzelquelle auf, daher hier nicht zitiert.
- Keine Angabe, welche Richtung (Zug, Scherung, Biegung) beim FDM-Butterfly-Key zuerst versagt.
- Kein direkter PLA-vs-PETG-Vergleich für Keys.

## 3. Koplanarität (Höhenversatz) und Lagetreue

### Takeaway
Nicht dokumentiert. Keine Quelle misst Höhenversatz oder Lagetreue von Dovetail-/Puzzle-Plattenverbindern. Die Gridfinity-/GridFlock-Praxis liefert nur qualitative Hinweise (Spalte, Spiel, Steifigkeit).

### Cited Findings
- GridFlock: Intersection-Puzzle-Verbinder können Spalte zwischen Segmenten lassen; Edge-Puzzle passe genauer — [GridFlock](https://github.com/yawkat/gridflock)
- Gridfinity-Baseplate-Kommentar: Mit Standardtoleranz bleiben Teile stecken, wenn Position und Drehung zufällig zusammenpassen (nur Suchtreffer) — [Printables Gridfinity Modular Baseplates](https://printables.com/model/360046-gridfinity-modular-baseplates/comments)
- Titel eines Designs: "CLICKbase: no-magnet, latching Gridfinity baseplate - all flush edges, easy expansion, very rigid" (nur Titel aus Suchtreffer; Seite lieferte 403, keine Messwerte) — [Printables CLICKbase](https://www.printables.com/model/982173-clickbase-a-no-magnet-latching-gridfinity-baseplat)
- Allgemeine FDM-Maßabweichung ca. ±0,1 mm pro Fläche bei guter Kalibrierung — [rahix.de](https://blog.rahix.de/design-for-3d-printing/)

### Inferences
- Ein klassischer Butterfly-Key sitzt in der Ebene und sperrt das Auseinanderziehen in der Ebene. Höhenversatz (Z) wird nur über Reibung/Biegesteifigkeit des Keys (Dicke) und über die Passfläche gehalten, nicht über die Dovetail-Hinterschneidung. Für Koplanarität ist daher eine ausreichende Key-Dicke (bei 6 mm Platte realistisch einige mm) und enge Passung in Z nötig; belegt ist das nicht.
- Lagetreue in der Ebene ist durch das Spiel begrenzt: Auslegungsspiel pro Seite s ergibt Gesamtspiel bis ca. 2s je Achse. Bei konischer (keilförmiger) Nut/Feder entlang der Schieberichtung lässt sich das Spiel am Ende aufheben; das ist eine Ableitung, keine belegte FDM-Praxis.
- Die Gesamtlagetreue eines 1264 x 900 mm-Rasters (ca. 6 x 4 Platten) summiert Spiele je Plattenfuge; Messung an einem Prototyp-Raster ist nötig.

### Gaps
- Keine veröffentlichten Messungen zu Höhenversatz, Fugenspalt oder Positionsabweichung bei Dovetail-/Puzzle-Plattenverbindungen.
- Keine Daten zur Wiederholgenauigkeit bei wiederholtem Auf- und Abbau (Verschleiß).
- Kein Beleg zu ChArUco-/Kalibriertafeln aus gedruckten Modulplatten gesucht oder gefunden (außerhalb des Fokus dieser Suche).

## 4. Montagerichtung: Einschieben von der Seite oder senkrecht; Eignung für von innen wachsendes Raster

### Takeaway
Plattenkanten-Schwalbenschwanz (Nut-Feder) ist reine Schiebemontage in der Ebene entlang der Kante. Butterfly-Keys werden senkrecht zur Plattenebene in eine Aussparung eingesetzt. Puzzle-Verbinder (GridFlock Edge) lassen sich teils von unten einsetzen. Nur Letztere erlauben beliebige Montagereihenfolge.

### Cited Findings
- Dovetail: Teile gleiten zusammen und verriegeln nur auf eine Weise (verhindert Falschmontage) — [DigiKey Maker.io](https://www.digikey.com/en/maker/blogs/2024/how-to-split-and-join-large-3d-prints)
- Ein Dovetail sollte nicht zwei plausible Einführrichtungen haben, falls eine die Zinken beschädigen könnte (nur Suchtreffer) — [Rapidmade](https://rapidmade.com/advanced-interlocking-joints-for-additive-manufacturing/)
- Butterfly-Key wird in eine negative Aussparung im Wirtsteil eingesetzt — [Wikiwand Butterfly joint](https://www.wikiwand.com/en/Butterfly_joint)
- GridFlock Edge-Puzzle: in Standardhöhe wird der männliche Teil nur von unten eingeschoben; bei Vollhöhe (ca. 10 mm) kann er von beiden Seiten eingedrückt werden — [GridFlock](https://github.com/yawkat/gridflock)
- Ein Design (HomeRacker-Dovetail-Platte) hält die Verriegelungsschnittstelle auf der Unterseite, sodass die Funktionsoberseite nach oben druckt (nur Suchtreffer) — [MakerWorld Omega-Connector](https://makerworld.com/models/2229922)
- Die Bambu-Studio-Dovetail-Verbindung erzeugt Schwalbenschwanz-Schnitte zum Zusammenschieben geschnittener Modelle (Funktion laut Wiki-Suchtreffer) — [Bambu Wiki Cut Tool](https://wiki.bambulab.com/en/software/bambu-studio/cut-tool)

### Inferences
- Plattenkanten-Nut-Feder: Jede neue Platte muss über die gesamte Kantenlänge (225 mm) eingeschoben werden. In einem 2D-Raster, das von innen nach außen wächst, ist das ab der zweiten angrenzenden Seite nicht mehr möglich; Montage nur zeilenweise (alle Platten einer Reihe gleichzeitig verschieben) oder mit Konizität/Anschlag.
- Butterfly-Keys und senkrecht eingesetzte Puzzle-Verbinder erlauben beliebige Reihenfolge und Wiederabbau einzelner Platten, wenn die Aussparung von der zugänglichen Seite her offen ist. Aussparung auf der Unterseite heißt: Platten müssen beim Verbinden von unten zugänglich sein (Raster erst als Ganzes legen und dann von unten die Keys einsetzen, oder Platten auf Distanz halten). Sichtseite (ChArUco) bleibt frei von Aussparungen.
- Offene Frage: Hält ein von unten eingesetzter Key in der Aussparung gegen Herausfallen/Durchhängen (Reibung, Clip, Schraube/Magnet nötig)? Nicht belegt.

### Gaps
- Keine Quelle zu Montagereihenfolgen in 2D-Rastern (von innen nach außen) für gedruckte Dovetail-Platten.
- Keine Belege zu Keys, die von unten eingesetzt werden und dort ohne Zusatzteil sicher halten.

## 5. Typische Fehler: Anpresskraft, Elefantenfuß, Verzug, Rattern, Bruch dünner Stege

### Takeaway
Belegt sind vor allem Passungsprobleme (zu stramm, Elefantenfuß, Klemmen) und Brüche an Ecken/dünnen Stegen. Rattern/Spiel durch zu großes Spiel wird nur indirekt angesprochen.

### Cited Findings
- Elefantenfuß verbreitert die erste Schicht und klemmt Gleitpassungen zuerst; Abhilfe: Elefantenfuß-Kompensation im Slicer, kleine Fase an der Basis (Suchtreffer nennt 0,4 mm x 45°, Einzelquelle unklar) — [QIDI Elefantenfuß](https://qidi3d.com/en-br/blogs/news/fix-3d-print-elephant-foot) (nur Suchtreffer)
- UF Makerspace: "Test drucken, Spiel anpassen, Fase ergänzen, Mouse Ear versuchen, neu drucken" — [UF Makerspace](https://makerspace.uflib.ufl.edu/services/3dprocess/recommended-software-for-3d-printing/designing-for-3d-printing-tolerances-on-the-mk4-and-xl/)
- Formlabs: zu enges Spiel erzeugt Presspassung, die schwer zu lösen ist (0,2 mm bei dünnen Teilen als Praxiswert); Spalt muss über die gesamte Fugenlänge laufen. Gerundete Zapfen zeigen Treppeneffekte durch Schichtlinien auf günstigen FDM-Druckern — [Formlabs](https://formlabs.com/blog/how-to-3d-print-interlocking-joints/)
- GridFlock: Ecken können abbrechen, Edge-Verbinder ohne Magnete labbrig, Intersection-Verbinder stramm bis Hammer nötig — [GridFlock](https://github.com/yawkat/gridflock)
- Manche Designs lassen Dovetail-Nuten an Ecken weg, um Verzug beim Druck zu begrenzen (nur Suchtreffer, Einzelaussage) — [Printables Gridfinity Modular Baseplates](https://printables.com/model/360046-gridfinity-modular-baseplates/comments)
- Zu lange Dovetails/große Lap-Flächen akkumulieren Toleranzfehler über die Länge (nur Suchtreffer) — [Rapidmade](https://rapidmade.com/advanced-interlocking-joints-for-additive-manufacturing/)
- Bambu-Studio-Dovetail-Cut kann nicht-mannigfaltige Kanten erzeugen und Fehler bei großen Modellen liefern (Forenberichte) — [Bambu Forum](https://forum.bambulab.com/t/dovetail-joints-not-cutting-properly/100209), [Bug oversized](https://forum.bambulab.com/t/bug-cut-tool-fails-to-generate-connectors-on-oversized-models/263637)
- Eine Quelle rät, Sizing nach Schichthöhe zu wählen und häufiger montierte Verbindungen mit größerem Spalt zu versehen (MakerWorld-Dovetail-Toleranztest, nur Suchtreffer) — [MakerWorld 132619](https://makerworld.com/models/132619)

### Inferences
- Bei 225 x 225 mm-Platten mit Kantennut über die volle Länge addieren sich Verzug (PLA/PETG, Plattenecken heben sich) und Elefantenfuß; das lange Nutprofil klemmt wahrscheinlich eher als kurze Keys. Kurze Keys mit wenigen Zentimetern Länge sind weniger anfällig.
- Verbindungspunkte nahe Plattenecken sind bruchgefährdet (GridFlock-Befund) und sollten mit Mindestwandstärke zum Rand ausgelegt werden (z. B. mehrere Wandlinien à 0,4 mm; konkreten Wert nicht belegt).
- Rattern (zu viel Spiel) und Klemmen (zu wenig) liegen eng zusammen; Auslegungsspiel plus Fase an der Fügekante und Elefantenfuß-Kompensation trennen beides.

### Gaps
- Keine quantitative Angabe zu Mindeststegbreite/Wandstärke an Nutflanken für 0,4 mm-Düse.
- Keine Daten zu Verzug von 225 x 225 x 6 mm-Platten mit Kantennut.
- Keine Quellen zu Schleifen/Verschleiß nach vielen Auf-/Abbauzyklen.

## 6. Druckbarkeit ohne Stützen

### Takeaway
Ein Schwalbenschwanz-Profil, das in der Ebene liegt und senkrecht zum Druckbett extrudiert wird, braucht keine Stützen. Stützen werden nur nötig, wenn die Verbindung quer zur Druckrichtung hinterschnitten ist (z. B. Tasche auf Unterseite mit Decke).

### Cited Findings
- Schwalbenschwänze seien in den meisten Orientierungen gut druckbar; ein Teil in zwei Hälften teilen, damit jede in der besten Orientierung gedruckt wird — [rahix.de](https://blog.rahix.de/design-for-3d-printing/)
- Interlocking-Verbindungen haben nicht immer eine ebene Auflagefläche, externe Stützen können nötig sein — [DigiKey Maker.io](https://www.digikey.com/en/maker/blogs/2024/how-to-split-and-join-large-3d-prints)
- Löcher am besten horizontal drucken; bei vertikalen Löchern oben Tropfenform statt Vollkreis — [UF Makerspace](https://makerspace.uflib.ufl.edu/services/3dprocess/recommended-software-for-3d-printing/designing-for-3d-printing-tolerances-on-the-mk4-and-xl/)
- GridFlock: Vollhöhen-Verbinder ohne Magnetebene können Überhänge/Stützbedarf erzeugen; female-Verbinder mit Zusatzsteg erlauben volle Höhe ohne Überhang — [GridFlock](https://github.com/yawkat/gridflock)
- Clip-Variante bei Gridfinity-Baseplates: Clip mit 2 Wänden, 0 Deckel/Boden, 0 % Infill (Einzelempfehlung, nur Suchtreffer) — [Gridfinity-Suchtreffer](https://www.printables.com/model/982173-clickbase-a-no-magnet-latching-gridfinity-baseplat)

### Inferences
- Plattenkanten-Dovetail und Butterfly-Key-Aussparung als Profil in XY, durch alle Schichten extrudiert, sind überhangfrei (alle Wände senkrecht). Der Key selbst liegt flach und ebenfalls ohne Stützen.
- Aussparung nur an der Unterseite (Tasche, nicht durchgehend): druckt man die Platte Sichtseite oben, entsteht ein Brückenbereich (Decke der Tasche, Spannweite = Keylänge/-breite, einige 10 mm), druckbar aber mit Hängern. Druckt man die ChArUco-Sichtseite nach unten (auf dem Druckbett), liegen die Taschen oben offen: kein Brücken, aber Bettstruktur auf der Kalibrierfläche. Alternativ durchgehende Aussparung (Key sichtbar/koplanar bündig) ohne Brücke.
- Das ist Ableitung aus Druckphysik, durch keine der gefundenen Quellen direkt gestützt.

### Gaps
- Keine Messung zu Brückenqualität von 20-30 mm Spannweiten bei Bambu-Druckern gesucht.
- Keine Quelle zu optimalen Nutprofil-Fasen für stützenfreien Druck (z. B. 45°-Grenze) ausdrücklich für Dovetails.
- Material-/Druckerprofile (PLA vs. PETG Schrumpf) nicht belegt.
