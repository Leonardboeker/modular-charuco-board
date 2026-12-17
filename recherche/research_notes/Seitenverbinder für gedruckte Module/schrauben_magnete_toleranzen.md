# Schraub- und Magnetverbindungen für 3D-gedruckte Modulplatten (225 x 225 x 6 mm) und FDM-Toleranzgrundlagen

Stand der Recherche: 2026-12-05. Zahlen wörtlich aus den Quellen; was nur Ableitung ist, steht unter "Inferences". Kein Treffer in Primärquellen von Prusa (Knowledge Base) und Bambu Lab (offizielles Wiki) zu Toleranztabellen; Hubs/Protolabs nur zu Snap-Fits. Wo nur Sekundärquellen vorliegen, ist das vermerkt.

---

## 1. Schraube + Mutterntasche, Heat-Set-Einsätze, direkte Schraube, Laschen/Verbindungsleisten (Maße, Auszugskräfte, Wandstärken, Randabstand, Ebnen der Kante)

### Takeaway
Für 6 mm Plattendicke ist ein M3-Heat-Set-Einsatz (Länge 5,7 mm) gerade noch unterzubringen, lässt aber nur ca. 0,3 mm Restboden, wenn man die übliche Regel "Einsatzlänge + 1 mm" einhält, passt also nicht ohne Durchbruch. Belegt sind: M3-Loch 4,0 mm (Datenblatt) bzw. 4,2 mm in CAD für ungebohrte FDM-Löcher (CNC Kitchen), Auszugskraft rund 1400 N bei kleinen Löchern, und eine Mutterntasche M3 von 5,456 mm Schlüsselweite x 2,4 mm Tiefe (Prusa-Forum, Messwerte aus Prusa-Teilen). Belastbare Zahlen für Mindestrand und Verbinderlaschen-Dicken (3D-gedruckt) fehlen weitgehend.

### Cited Findings

**Heat-Set-Einsätze (Bohrung, Tiefe, Temperatur)**
- CNC Kitchen (Primärquelle, M3-Einsatz, Polymaker PolySonic PLA, CORE One L): gedruckte Löcher kamen ca. 0,25 mm kleiner heraus als in CAD; getestet wurden Lochdurchmesser 3,6 bis 4,6 mm, je 3 Probekörper; Auszugskraft bei kleinen Durchmessern im Mittel ca. 1400 N (rund 150 kg), fällt mit größerem Loch langsam, dann sprunghaft; gedruckt bei 4,2 mm CAD noch ca. 90 % des Maximums; bei gebohrten Löchern großer Abfall zwischen 4,1 und 4,2 mm — [CNC Kitchen: Are Our Heat-Set Insert Datasheets Wrong?](https://www.cnckitchen.com/blog/are-our-heat-set-insert-datasheets-wrong)
- Dieselbe Quelle: Knurl-Außendurchmesser des M3-Einsatzes 4,6 mm, Datenblatt-Lochmaß 4,0 mm; empfohlener CAD-Durchmesser (gedruckt, dieser Aufbau) 4,2 mm; allgemein 0,2 bis 0,3 mm auf das Datenblatt-Maß aufschlagen; Lötkolben 240 °C mit Einsetzhilfe; Gratbildung unter dem Einsatz bis 4,0 mm (gedruckt), bei 4,2 mm "about right" — [CNC Kitchen](https://www.cnckitchen.com/blog/are-our-heat-set-insert-datasheets-wrong)
- Dieselbe Quelle: Zum Wandaufbau nur "viele Wände und hohe Füllung, damit der Kunststoff nicht vor dem Einsatz versagt"; keine Zahl — [CNC Kitchen](https://www.cnckitchen.com/blog/are-our-heat-set-insert-datasheets-wrong)
- Einsatztabelle (Einsatzlänge / Außen-Ø / empfohlenes Loch): M2x3: 3,0 / 3,6 / 3,2 mm; M3x5,7: 5,7 / 4,6 / 4,0 mm; M4x8,1: 8,1 / 6,3 / 5,7 mm; M5x9,5: 9,5 / 7,1 / 6,5 mm — [QIDI Guide](https://qidi3d.com/blogs/guides/heat-set-inserts-3d-prints) (Sekundärquelle, Hersteller-Blog)
- Starttiefe Sackloch = Einsatzlänge + 1 mm (M3x5,7: 6,7 mm); Wandstärke = (Dom-Außen-Ø minus Einsatz-Außen-Ø) / 2; Beispiel: 10-mm-Dom um 4,6-mm-Einsatz gibt ca. 2,7 mm je Seite; QIDI nennt keinen Mindestwert, Randabstand nicht genannt — [QIDI Guide](https://qidi3d.com/blogs/guides/heat-set-inserts-3d-prints)
- Prusa-Produktseite (CNC-Kitchen-Einsätze): Einbautemperatur = Drucktemperatur + 10 bis 20 °C (Bullet: +10 °C), Loch "gerade groß genug, dass der Einsatz leicht eingedrückt wird und kein Grat unter dem Einsatz bleibt"; keine Auszugswerte und keine Lochmaße im Text (nur als Bild) — [Prusa: Heat Set Inserts M3 short](https://www.prusa3d.com/product/heat-set-inserts-m3-short-100-pcs/)
- Prusa-Forum (Nutzerbeitrag, nicht offiziell): M3-short-Einsatz (Voron-Stil) Loch 4,5 mm Ø und mindestens 4,0 mm tief — [Prusa Forum: Hole for heat set insert](https://forum.prusa3d.com/forum/prusaslicer/hole-for-heat-set-insert/)
- Wandstärke um M3-Einsatz, nur Sekundärquellen: mindestens 1,5 mm bzw. 1,6 mm Kunststoff um das Loch (M4: 2 bzw. 2,1 mm, M5: 2,5 bzw. 2,6 mm); Faustregel "mindestens 2 x Einsatzdurchmesser" konservativer; diese Zahlen sind laut Suchzusammenfassung nicht gegen CNC Kitchen verifiziert — [Zusammenfassung zu CNC Kitchen / Drittseiten, u. a. Emrld Labs](https://emrldlabs.com/blog/heat-set-threaded-inserts-hole-sizing-install-strength/)
- Emrld Labs (Sekundärquelle) zitiert CNC Kitchen aus dem Test von 2019: Schraube direkt in massivem Kunststoff ca. 142 kg Auszug, billiger Einsatz 39 kg (M3), Mittelklasse-Einsatz ca. 157 kg; Drehmoment bei Einsätzen ca. 3 bis 4 Nm (Schraubenkopf versagte zuerst), Schraube in blankem Kunststoff ca. 1 Nm (ausgerissen); Einbau bei Print-Temp + 10 bis 20 °C (PLA ca. 225 °C, PETG ca. 245 °C); Lochtiefe Einsatzlänge + 1 bis 2 mm — [Emrld Labs](https://emrldlabs.com/blog/heat-set-threaded-inserts-hole-sizing-install-strength/); Hackaday-Bericht über das Original bestätigt qualitativ: Einsätze der Mittelklasse besser als der teuerste, billigste Einsatz schwächer als eine direkt eingedrehte Schraube in untermaßigem Loch; M3-Schraube versagte in allen Einsatztests vor dem Einsatz — [Hackaday 2019](https://hackaday.com/2019/12/12/are-you-getting-your-moneys-worth-from-threaded-inserts/)
- Sculpteo (anderes Verfahren: MJF PA12, Messing-Heat-Set M2 bis M6): Auszugskraft 477 N (M2 short) bis über 1800 N (M5, M6) mit empfohlener Geometrie; längere und etwas größere Einsätze geben höhere Auszugskraft; M2 short: Bohrung 3,3 mm, Außen-Ø 5,51 mm — [Suchzusammenfassung zu Sculpteo](https://www.sculpteo.com/en/3d-learning-hub/design-guidelines/pull-out-resistance-of-threaded-inserts-testing-and-results/) (Seite selbst per Fetch 403; Tabelle für M3/M4 nicht ausgelesen; nicht FDM)

**Mutterntasche (Sechskant)**
- Prusa-Forum, Nutzer tdk408, Messwerte aus Prusa-Teilen (keine offizielle Spezifikation): M3 Durchgangsloch 3,286 mm; Gewindeschneid-Loch 2,791 mm; Sechskanttasche 5,456 mm Schlüsselweite x 2,4 mm tief; Quadratmutter-Tasche 5,600 x 2,150 mm — [Prusa Forum: precise dimensions of screw holes and nut pockets](https://forum.prusa3d.com/forum/english-forum-general-discussion-announcements-and-releases/designers-and-engineers-here-are-the-precise-dimensions-of-screw-holes-and-nut-pockets)
- Hubs: Einbettmutter mit 0,2 mm Offset rundum (0,1 mm je Seite) für lose Passung beginnen; Tasche typisch knapp unter bündig; Mindestwandstärke um ein Gewinde gleich Schraubendurchmesser (M5 = 5 mm); gedruckte Gewinde kleiner als M5 vermeiden; Selbstschneider "nicht optimal für wiederholtes Lösen", Heat-Set-Einsätze/Einschlagmuttern/Einbettmuttern für wiederholte Montage besser — [Hubs: Threaded Fasteners](https://www.hubs.com/knowledge-base/how-assemble-3d-printed-parts-threaded-fasteners/)
- Allgemeine Regel (Sekundärquelle): Tasche = Mutter-Schlüsselweite + 0,1 bis 0,4 mm, Höhe + 0,2 mm; M3-Referenz in OpenSCAD-Gist: Schlüsselweite 5,5 mm, Dicke 3 mm — Suchzusammenfassung, Quellen u. a. [Printago](https://printago.io/guides/how-to-add-screw-holes-to-a-3d-print) und [Gist](https://gist.github.com/Stemer114/407c6a91e005120f56a5d47b98209631)

**Direkte Schraube in Kunststoff (Selbstschneiden), Lochmaße für Bambu-Drucker**
- MakerWorld (Post im Bambu-Forum), Maschinenschrauben direkt ins Loch: PLA M3: horizontal 2,90 mm / vertikal 2,72 mm; M4: 3,75 / 3,55 mm; PETG Basic M3: 2,90 / 2,72 mm; M4: 3,75 / 3,55 mm; PETG HF M3: 2,90 / 2,60 mm; Einschraubtiefe M3 5,0 mm bei 0,25 N·m, M4 5,0 mm bei 0,40 N·m; Standard 2 Wände um das Loch, bei großen Selbstschneidern 3 Wände; Einschraubtiefe für tragende Verbindungen 2 bis 2,5 x Gewinde-Außendurchmesser (M3: 7,5 mm), nicht tragend 1,5 bis 2 x — [Bambu Forum: How to Design Screw Holes](https://forum.bambulab.com/t/how-to-design-screw-holes-for-3d-printing/217352)
- Uni-Lab-Wiki (Bambu H2D Pro): Schraube schneidet in Kunststoff: Toleranz -0,2, -0,1 oder 0 mm; per Schraubendreher festgezogen: -0,1 oder 0 mm; handfest: 0 mm oder leicht lose; Messing-Einsatz: Einsatz-Außen-Ø und Herstellerlochmaß verwenden — [UAL CCI Wiki](https://wiki.cci.arts.ac.uk/books/digital-fabrication-lab/page/design-the-clearance-and-tolerance-yC5)
- UMich-Ressource (via Suche): Loch 0,2 mm größer als Schraubendurchmesser für "Tapped-Hole-Effekt" und 3 bis 4 Wandschleifen in Bambu Studio — [UMich Deep Blue](https://deepblue.lib.umich.edu/data/downloads/8s45qb25h?locale=fr) (Zahl nur aus Suchzusammenfassung)
- Direktes Eindrehen ist empfindlich gegenüber wiederholtem Lösen; Messing-Einsatz übliche Alternative; Kunststoff-Selbstschneider (BT-Schrauben) vor Metall-Selbstschneidern bevorzugt — [Formlabs](https://formlabs.com/eu/blog/adding-screw-threads-3d-printed-parts/) und [Hubs](https://www.hubs.com/knowledge-base/how-assemble-3d-printed-parts-threaded-fasteners/) (Aussagen laut Suchzusammenfassung)

**Verschraubte Laschen / Verbindungsleisten auf der Unterseite, Ebnen der Kante (Senkung/Flachkopf)**
- Gridfinity-Ökosystem als Analogie: Basisplatten-Kacheln werden über Unterseiten-Taschen mit X-Verbindern ("Bottom X-connectors", werkzeuglos), Puzzle-Randverbinder, Klipse oder 6x2-mm-Magnete in Schlitzen verbunden; Puzzle-Verbinder ohne Magnete können fragil sein; keine Quelle gefunden für eine verschraubte Lasche auf der Unterseite — [MakerWorld Parametric Drawer Baseplate Auto-Split](https://makerworld.com/es/models/2246126-parametric-gridfinity-drawer-baseplate-auto-split), [GridFlock](https://github.com/yawkat/gridflock), [CLICKbase](https://www.printables.com/model/982173-clickbase-a-no-magnet-latching-gridfinity-baseplat)
- Zu Senkung/Flachkopf-Maßen (M3-Senkkopf-Ø, Senkungstiefe) fand die Recherche keine FDM-spezifische Quelle; das Prusa-Forum nennt für Senkungen/Kopfmaße ausdrücklich nichts — [Prusa Forum](https://forum.prusa3d.com/forum/english-forum-general-discussion-announcements-and-releases/designers-and-engineers-here-are-the-precise-dimensions-of-screw-holes-and-nut-pockets)
- Bambu-Forum-Post: Einlauffase 45°, Tiefe etwas mehr als die halbe Differenz zwischen Gewinde-Außen-Ø und Lochdurchmesser; Überhang am oberen Lochrand 20 bis 30° trimmen (relevant für Fasen/Senkungen) — [Bambu Forum](https://forum.bambulab.com/t/how-to-design-screw-holes-for-3d-printing/217352)

### Inferences
- Bei 6 mm Platte bleibt für einen M3x5,7-Einsatz selbst bei Loch-Tiefe = Einsatzlänge nur 0,3 mm Boden; "Länge + 1 mm" (QIDI/Emrld) ist nicht einhaltbar. Optionen: Einsatz kürzer (M3x3, "short"; Prusa verkauft M3 short mit 3 mm Länge), Einsatz im verdickten Dom/Rippe an der Kante, oder Durchgangsbohrung mit Mutterntasche statt Einsatz. Eine Zahl für Auszugskraft eines kurzen Einsatzes in 6-mm-Platte habe ich nicht gefunden.
- Die ca. 1400 N von CNC Kitchen gelten für die dortige Dom-Geometrie mit vielen Wänden und tiefem Sackloch, nicht für eine 6-mm-Platte mit kurzer Randwand; sie sind eine Obergrenze, keine Auslegungszahl.
- Mutterntasche ist für 6 mm Platte ohne Aufdickung meist machbar (Mutter M3 2,4 mm hoch); die tragende Restschicht über/unter der Tasche muss mindestens aus 2 bis 3 Schichten/Perimetern bestehen (eigene Annahme, nicht belegt).
- Für Wiederholmontage sind nach Hubs Heat-Set-Einsatz oder Mutterntasche besser als Selbstschneiden.

### Gaps
- Keine Mindest-Randabstand-Zahl (Einsatz-Mitte bis Plattenkante) in FDM gefunden.
- Keine Auszugskraft für Einsätze in 6-mm-Platten (nur Dom-/Dickwand-Tests).
- Keine Prusa-Knowledge-Base-Seite zu Heat-Set-Einsätzen erreichbar (help.prusa3d.com-URLs lieferten 404); die Prusa-Lochmaße stehen nur als Bild auf der Produktseite.
- Keine belegten Maße für Senkung/Flachkopf bei M3/M4 im FDM-Kontext und keine Dicken/Breiten bewährter gedruckter Verbinderlaschen.
- Sculpteo-Tabelle (M3/M4) per Fetch nicht lesbar (403).
- CNC-Kitchen-Seite nennt Datum nicht im ausgelesenen Text; Suchzusammenfassung deutet auf 2026 hin.

---

## 2. Eignung gegen Höhenversatz (Biegesteifigkeit gedruckter Verbinder vs. Alu/Stahl-Flachband), Passstifte/Zentrierstifte

### Takeaway
Es gibt keine gefundene Messung der Biegesteifigkeit gedruckter Flachverbinder. Belegt sind nur die Materialkennwerte von Bambu PLA Basic (Biegemodul ca. 2750 MPa in X-Y, 2370 MPa in Z). Für Passstifte gibt das UAL-Wiki für Bambu 0,1 bis 0,15 mm Spiel für Ausricht-Pin-und-Loch, 0,15 bis 0,2 mm für lösbare Teile.

### Cited Findings
- Bambu PLA Basic (Datenblatt V2.0): Young-Modul 2680 +/- 130 MPa (X-Y), 2160 +/- 90 MPa (Z); Zugfestigkeit 39 +/- 2 / 35 +/- 3 MPa; Bruchdehnung 12,2 +/- 0,4 % (X-Y) / 7,5 +/- 0,3 % (Z); Biegemodul 2750 +/- 60 MPa (X-Y), 2370 +/- 50 MPa (Z); Biegefestigkeit 76 +/- 3 / 68 +/- 2 MPa (Zuordnung der Zahlen aus verschobenem PDF-Text; bitte gegen das Original prüfen) — [Bambu PLA Basic TDS (Kopie bei additive-x)](https://www.additive-x.com/shop/mpattachments/file/viewonline/id/494/product_id/2236)
- Bambu PETG Basic: Young-Modul 1460 +/- 190 MPa (X-Y), 1120 +/- 130 MPa (Z); Zugfestigkeit 48 +/- 5 / 39 +/- 3 MPa — Suchzusammenfassung zu [additive-x PETG Basic TDS](https://www.additive-x.com/shop/mpattachments/file/viewonline/id/580/product_id/2330) (nicht selbst ausgelesen)
- Bambu H2D Pro, Toleranz pro Lochseite: Press-Fit 0 bis 0,05 mm; Pin-und-Loch zur Ausrichtung 0,1 bis 0,15 mm; lösbare Teile 0,15 bis 0,2 mm; Gelenke/Gleitteile 0,15 bis 0,2 mm; freie Bewegung 0,2 mm und mehr; "0 mm kann auch bei Bambu noch zu eng sein" — [UAL CCI Wiki](https://wiki.cci.arts.ac.uk/books/digital-fabrication-lab/page/design-the-clearance-and-tolerance-yC5)
- Beispielrechnung des Wikis: 10-mm-Pin mit 0,1 mm je Seite gibt 10,2-mm-Loch; Ultimaker S7: 0,2 mm je Seite für Ausrichtung, 0,3 mm lösbar — [UAL CCI Wiki](https://wiki.cci.arts.ac.uk/books/digital-fabrication-lab/page/design-the-clearance-and-tolerance) (Bambu-Werte nicht auf andere Drucker übertragen)
- Dowel-Löcher weichen vom CAD ab (thermische Kontraktion), laut Kursaufgabe der Colorado Mesa University; Präzisionswerkzeug-Hinweis: bei Sacklöchern Entlüftung (Relief-Bohrung oder Abflachung) vorsehen, damit eingeschlossene Luft das Fügen nicht behindert — Suchzusammenfassung, [Colorado Mesa](https://org.coloradomesa.edu/~matorres2/forms/3DPrintAssignment.pdf) und [Fictiv](https://www.fictiv.com/articles/slip-fit-tolerances-and-geometry)
- Lochunterschreitung hängt von der Größe ab: Bambu-Forum-Messung PLA, Soll 3/4/5/6 mm ergab 2,46/3,49/4,48/5,34 mm; 12,95-mm-Loch: PLA 12,70, PETG 12,85 mm — [Bambu Forum: Improving dimensional accuracy on H2D with PETG HF](https://forum.bambulab.com/t/improving-dimensional-accuracy-on-bambu-lab-h2d-with-petg-hf/159931?page=3) (Nutzermessungen, Seite nicht vollständig gelesen)
- Hubs-Warnung: Kein Hubs-Dokument konnte für allgemeine FDM-Toleranzen gelesen werden (der Design-Guide-Link lieferte 404); Hubs gibt nur für Snap-Fits 0,5 mm Spiel (FDM) gegenüber 0,3 mm (SLS/SLA/MJF) an — [Hubs: Snap-Fit Joints](https://hubs.com/knowledge-base/how-design-snap-fit-joints-3d-printing)

### Inferences
- Reine Biegesteifigkeitsrechnung (b x t^3 / 12 mal E; E-Werte: PLA 2750 MPa aus dem Bambu-Datenblatt, Aluminium ca. 70 000 MPa und Stahl ca. 200 000 MPa als allgemeines Ingenieurwissen, nicht aus einer Quelle der Recherche): Ein 3 mm dickes gedrucktes PLA-Band ergäbe je Breiteneinheit EI von etwa 6200 N·mm^2/mm; ein 1,5 mm Aluminiumband etwa 19 700, ein 1 mm Stahlband etwa 16 700. Das heißt: 1 mm Stahl oder 1,5 mm Alu ist etwa 3x steifer als 3 mm PLA, bei einem Drittel bis der Hälfte der Dicke. Ein gedruckter Verbinder müsste ca. 4 bis 5 mm dick sein, um 1 mm Stahl zu erreichen (EI wächst mit t^3). Das ist eigene Rechnung, keine Messung; Schichtrichtung, Kriechen von PLA unter Dauerlast und Lochschwächung sind darin nicht berücksichtigt.
- Höhenversatz an einer Kante wird nicht durch den Pin selbst verhindert, sondern durch eine Verbindung mit Hebelarm: die Verbinderlasche muss über beide Platten eine Kontaktlänge haben, die den Versatz durch Kippen der Lasche begrenzt; Passstift 3 mm in 3,2-mm-Loch lässt rechnerisch Spiel von etwa 0,1 mm je Seite, das sich als Lageversatz summiert (eigene Ableitung aus dem UAL-Wiki-Wert).

### Gaps
- Keine gefundene Quelle, die Biegesteifigkeit/Durchbiegung gedruckter Flachverbinder gegen Alu-/Stahlflachband misst.
- Keine Quelle für Pin-Durchmesser/-Tiefe als Passstift-Standard (3-4 mm) im FDM-Kontext; nur allgemeine Spiel-Werte.
- PETG-Biegemodul von Bambu nicht gefunden (nur Young-Modul).

---

## 3. Magnete (Neodym 6x3, 8x3 mm in Taschen): Haltekraft, Polung, Rastung, Positionsgenauigkeit, Nachteile

### Takeaway
Supermagnete gibt für 6x3 mm N45 etwa 0,99 kg (ca. 9,71 N) und für 8x3 mm N45 ca. 1,5 kg (ca. 14,7 N) Haftkraft an, gemessen senkrecht gegen eine 2 cm dicke Stahlplatte; schon 0,5 mm Luft/Kunststoff halbiert die Kraft, und seitliche Verschiebekraft beträgt nur etwa 15 bis 20 % des Nennwerts. Für Positionsgenauigkeit sind Magnete allein deshalb nicht ausreichend.

### Cited Findings
- 6x3 mm, N45, axial magnetisiert, vernickelt, Haftkraft ca. 0,99 kg (ca. 9,71 N), Toleranz +/- 0,1 mm, max. Betriebstemperatur 80 °C — [supermagnete S-06-03-N](https://www.supermagnete.de/scheibenmagnete-neodym/scheibenmagnet-durchmesser-6mm-hoehe-3mm_S-06-03-N)
- 8x3 mm, N45, axial, Haftkraft ca. 1,5 kg (ca. 14,7 N), Toleranz +/- 0,1 mm, max. 80 °C — [supermagnete S-08-03-N](https://www.supermagnete.de/scheibenmagnete-neodym/scheibenmagnet-durchmesser-8mm-hoehe-3mm_S-08-03-N)
- Anderer Hersteller: RS PRO 6x3 mm N35: 0,74 kg — [RS](https://de.rs-online.com/web/p/neodym-magnete/2192237) (Suchzusammenfassung)
- Messbedingung und Einflüsse: Nennwert nur bei senkrechtem Zug gegen eine 2 cm dicke Stahlplatte; 0,5 mm Spalt kann die Haftkraft halbieren; bei seitlichem Abscheren nur etwa 15 bis 20 % des Nennwerts (Beispiel: 1 kg gegen Rutschen braucht mindestens 6 kg Haftkraft); S235 minus ca. 5 %, E360 minus ca. 30 %; Stapeln erhöht die Kraft, bis die Stapelhöhe der Hälfte des Scheiben-Ø entspricht — [supermagnete FAQ: Haftkraft](https://supermagnete.de/eng/faq/force). Hinweis: Diese Angaben beziehen sich auf Magnet gegen Stahl; Magnet-gegen-Magnet-Werte (Paarung in zwei Platten) wurden nicht gefunden.
- Taschenmaße (Printago): Ø = Magnet + 0,1 mm (Presssitz), +0,2 mm (normal), +0,4 mm (lose, zum Kleben); Tiefe +0,2 mm; 6x3 mm: Ø 6,1 / 6,2 / 6,4 mm x 3,2 mm tief; 8x3 mm nicht angegeben (nur Extrapolation); ringsum mindestens 0,3 mm Kunststoff — [Printago: Magnet holes](https://printago.io/guides/how-to-add-magnet-holes-to-a-3d-print)
- Bambu-Forum: Hohlraumhöhe = Magnetdicke + 0,2 mm, Öffnung = Magnet-Ø + 0,4 mm; MakerWorld-Designer: Taschentiefe als ganzzahliges Vielfaches der Schichthöhe — Suchzusammenfassung, [Bambu Forum: Ways to optimise a magnet socket](https://forum.bambulab.com/t/ways-to-optimise-a-magnet-socket/205493)
- Kleber: Strong Kleber für Metall und Kunststoff; in einem Nutzerbericht löste sich Gorilla Glue von Druck und Magnet, Polyurethankleber (Shoe Goo) hielt so stark, dass der Magnet beim Bruch am Teil blieb — Suchzusammenfassung, [Google Groups Gluing Magnets](https://groups.google.com/g/3d-printing-tips--tricks/c/3q6tj7PIJ_g)
- Polung: Bei modularen Designs ist die Polung die Hauptfalle; ein Blender-Add-on markiert Taschen mit Polarität und erzeugt passende Gegenpaare — Suchzusammenfassung, [MakerWorld 2999657](https://makerworld.com/models/2999657)
- Rastung/Praxis: Hobbydesign mit 5-mm-Kugelmagneten, die sich frei drehen, funktioniert bis ca. 200 g Kachelgewicht; schwerere Kacheln oder raue Oberflächen verlieren den "Klick"-Effekt — Suchzusammenfassung, [cgtrader hexa tile lattice](https://www.cgtrader.com/3d-print-models/hobby-diy/electronics/hexa-tile-lattice-inverted-magnetic-connector-concept)
- Patent zu Polymagneten: Magnete richten Module leicht aus; Pegs/Löcher oder Rippen können zusätzlich ergänzt werden — Suchzusammenfassung, [US 12133592](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12133592)

### Inferences
- Bei 6x3 mm mit nominal ca. 9,7 N und 0,4 mm Kunststoffabdeckung (eingebettete Tasche) bleibt nach der 0,5-mm-Faustregel pro Magnetpaar nur noch grob die Hälfte; ein Paar Magnetscheiben beidseitig gedruckt abgedeckt wäre also im Bereich einiger Newton (Magnet-gegen-Magnet-Messung fehlt).
- 225-mm-Platten sind ca. wenige hundert Gramm schwer (6 mm PLA, Annahme); selbst mehrere Magnete je Kante halten ein Verschieben in der Ebene (nur 15 bis 20 % in Scherrichtung) nur schwach, dienen also eher als Haltehilfe beim Auflegen, nicht als Lagesicherung. Kombination mit Passstift oder Verzahnung ist plausibel (und im Patent erwähnt), aber nicht als bewährter Standard für 225-mm-Platten belegt.
- Nachteile ergeben sich aus der Quellenlage: Polungsfehler, Kleber-Haltbarkeit in gedruckten Taschen, Kraftverlust durch Spalt, 80 °C Grenze (PLA wird vorher weich).

### Gaps
- Keine Magnet-gegen-Magnet-Haftkraft (6x3, 8x3) in gedruckten Taschen mit Abdeckschicht gefunden.
- Keine Messung zur Positionsgenauigkeit/Lagetoleranz magnetisch verbundener Kacheln.
- Keine Angabe zu Drehen/Verschieben quantitativ; nur qualitative Hinweise.

---

## 4. FDM-Toleranztabellen (Loch-/Steckspiel pro Seite, Elefantenfuß, Schrumpf PLA/PETG): Presspassung, Gleitsitz, Spielpassung bei 0,4 mm Düse

### Takeaway
Die belastbarste Tabelle für Bambu-Drucker liefert das UAL-CCI-Wiki (Press-Fit 0 bis 0,05 mm, Ausricht-Pin 0,1 bis 0,15 mm, lösbar 0,15 bis 0,2 mm pro Seite); Hubs liefert nur 0,5 mm Spiel für FDM-Snap-Fits. Offizielle Seiten von Prusa und Bambu Lab mit Toleranztabelle und Schrumpfwerten (PLA/PETG in %) wurden nicht gefunden; gemessen ist nur, dass gedruckte Löcher kleiner ausfallen (ca. 0,25 mm bei CNC Kitchen).

### Cited Findings
- Bambu H2D Pro (Uni-Lab-Wiki), Toleranz je Lochseite: Press-Fit 0 bis 0,05 mm; Pin und Loch zur Ausrichtung 0,1 bis 0,15 mm; lösbar 0,15 bis 0,2 mm; Gelenke/Gleitteile 0,15 bis 0,2 mm; freie Bewegung/große Kontaktflächen 0,2 mm und mehr — [UAL CCI Wiki](https://wiki.cci.arts.ac.uk/books/digital-fabrication-lab/page/design-the-clearance-and-tolerance-yC5)
- Ultimaker S7 (gleiches Wiki): Press-Fit 0,2 mm; Ausricht-Pin 0,2 mm; lösbar 0,3 mm; Gelenke 0,3 mm und mehr; frei 0,4 mm und mehr je Seite; Bambu-Werte dort angewandt führen zu verklemmten Teilen — [UAL CCI Wiki](https://wiki.cci.arts.ac.uk/books/digital-fabrication-lab/page/design-the-clearance-and-tolerance-yC5)
- Wiki-Hinweis: Passung hängt von Material, Druckrichtung, Elefantenfuß/Quetschung der ersten Schicht, Wandstärke und Teileform ab; runde und eckige Löcher können verschiedene Toleranzen brauchen, kleine runde Löcher sind am unzuverlässigsten — [UAL CCI Wiki](https://wiki.cci.arts.ac.uk/books/digital-fabrication-lab/page/design-the-clearance-and-tolerance-yC5)
- Hubs: 0,5 mm Spiel für FDM-Snap-Fits (0,3 mm für SLS/SLA/MJF/Material Jetting); Hubs sagt, es gebe keine strikten Toleranzregeln, abhängig von Druckerkalibrierung und Material — [Hubs: Snap-Fit Joints](https://hubs.com/knowledge-base/how-design-snap-fit-joints-3d-printing) (Zahlen laut Suchzusammenfassung)
- Hubs: Allgemeine Selbsttests: kleine Probeteile vorab drucken; Hubs-Seite zu Gewinden empfiehlt 0,1 mm je Seite für Einbettmuttern — [Hubs: Threaded Fasteners](https://www.hubs.com/knowledge-base/how-assemble-3d-printed-parts-threaded-fasteners/)
- Lochunterschreitung: CNC Kitchen ca. 0,25 mm (M3-Loch, PLA, CORE One L) — [CNC Kitchen](https://www.cnckitchen.com/blog/are-our-heat-set-insert-datasheets-wrong); Bambu-Forum-Nutzermessung PLA: 3 mm Soll gibt 2,46 mm, 4 mm gibt 3,49 mm, 5 mm gibt 4,48 mm, 6 mm gibt 5,34 mm; PETG HF ca. 0,27 mm Abweichung, PLA ca. 0,5 mm (Nutzerangabe) — [Bambu Forum](https://forum.bambulab.com/t/improving-dimensional-accuracy-on-bambu-lab-h2d-with-petg-hf/159931?page=3)
- Laut Suche: ein 10-mm-Loch kann 9,7 mm drucken (Sovol/Snapmaker/zbotic-Blogs, Herstellerblogs, keine Primärdaten) — [Sovol](https://www.sovol3d.com/blogs/news/fdm-3d-printing-tolerances-clearances-how-to-design-parts-that-fit)
- Bambu-Forum-Rat zu Gewinden: Schraubenloch 0,2 mm größer plus 3 bis 4 Wände (UMich-Ressource) — [UMich Deep Blue](https://deepblue.lib.umich.edu/data/downloads/8s45qb25h?locale=fr)

### Inferences
- Für die Platten (Löcher Ø 3 bis 8 mm, 0,4-mm-Düse, Bambu) ist ein Abzug/Aufschlag von etwa 0,1 bis 0,3 mm je nach Lochgröße zu erwarten; da die Unterschreitung bei kleinen Löchern prozentual größer ausfällt (Bambu-Forum-Daten), sollte ein Testcoupon mit Lochreihe (z. B. 3,0/3,1/3,2/3,3 mm für Passstift) gedruckt werden, statt eine Tabelle zu übernehmen.
- Für Passstift + Loch gibt die Bambu-Tabelle 0,1 bis 0,15 mm Spiel je Seite für Ausrichtung, 0,15 bis 0,2 mm für lösbar; bei Plattenraster mit mehreren Platten summiert sich das Spiel, es sei denn, die Stifte sitzen presspassend in einer Platte und gleiten in der anderen.

### Gaps
- Keine offizielle Prusa-Knowledge-Base-Toleranztabelle und kein offizielles Bambu-Lab-Wiki-Dokument zu Toleranzen erreichbar (nur Drittquellen); im Auftrag genannte Quellen Prusa/Bambu/Hubs-Protolabs/CNC-Kitchen-Toleranztabellen nicht vollständig auffindbar.
- Keine Zahlenangabe zu Elefantenfuß (mm) und Schrumpf PLA/PETG in Prozent aus einer verlässlichen Quelle gefunden; Hubs-Design-Guide-Seite lieferte 404.
- Protolabs: nicht recherchiert/keine Treffer.

---

## 5. Übliche Kombinationen für wiederholtes Auf-/Abbauen (z. B. Passstift + Schraube)

### Takeaway
Hubs nennt für wiederholte Montage Heat-Set-Einsätze, Einschlagmuttern und Einbettmuttern als geeignet und Selbstschneider als ungeeignet; Gridfinity-Plattenverbinder und Modulsysteme nutzen entweder mechanische Verbinder (Klipse, X-Verbinder, Puzzle) oder Magnete, teils mit Ausrichtfeatures. Eine dokumentierte "Passstift + Schraube"-Praxis für gedruckte Platten dieser Größe wurde nicht gefunden.

### Cited Findings
- Selbstschneidende Schrauben "nicht optimal für wiederholtes Lösen"; Heat-Set-Einsätze, Tap-in-Einsätze, Einbettmuttern erleichtern wiederholte Montage; gedruckte Gewinde kleiner als M5 vermeiden — [Hubs: Threaded Fasteners](https://www.hubs.com/knowledge-base/how-assemble-3d-printed-parts-threaded-fasteners/)
- Direktes Eindrehen sehr empfindlich gegenüber Wiederholungen; Messing-Einsatz übliche Alternative — [Formlabs](https://formlabs.com/eu/blog/adding-screw-threads-3d-printed-parts/) (laut Suchzusammenfassung)
- Verbindungskonzepte in Open-Source-Modulsystemen (Gridfinity): Unterseiten-X-Verbinder, Klipse, Puzzle-Randverbinder, 6x2-mm-Magnete in Schlitzen; Magnetplatten verkleinern Fertigungstoleranz-Probleme nicht, sondern Ausrichtung kommt aus der Geometrie der Verbinder — [GridFlock](https://github.com/yawkat/gridflock), [CLICKbase](https://www.printables.com/model/982173-clickbase-a-no-magnet-latching-gridfinity-baseplat), [MakerWorld Auto-Split](https://makerworld.com/es/models/2246126-parametric-gridfinity-drawer-baseplate-auto-split)
- Patent mit überlappenden Kanten (Unterlege-/Überlappkante) und Verbindern, die Ausrichtung erzwingen, gegen Höhenversatz bei Bodenkacheln — Suchzusammenfassung, [US 8756882](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8756882) und [US 8646242](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8646242)
- Tolerierung und Spiel für Pins in Löchern: siehe Abschnitt 2 und 4 (UAL-Wiki Bambu: 0,1 bis 0,15 mm je Seite für Ausrichtung) — [UAL CCI Wiki](https://wiki.cci.arts.ac.uk/books/digital-fabrication-lab/page/design-the-clearance-and-tolerance-yC5)

### Inferences
- Eine plausible, aber aus den Quellen nicht als Standard belegte Kombination für das Projekt: Passstift (z. B. 3 bis 4 mm, ein Ende presspassend, das andere 0,1 bis 0,15 mm Spiel) für die Lage in der Ebene, plus M3-Schraube mit Heat-Set-Einsatz oder Mutterntasche und flacher Lasche auf der Unterseite für Höhe und Zug; Magnete nur als Montagehilfe. Beleg nur als Kombination der Einzelaussagen oben.
- Gridfinity-Beispiele sind für kleine Platten (ca. 42-mm-Raster) gedacht und zeigen Muster, keine Auslegungswerte für 225-mm-Platten.

### Gaps
- Keine Quelle, die eine "Passstift + Schraube"-Kombination an gedruckten Platten ähnlicher Größe dokumentiert (Search 'dowel pins' lieferte nur allgemeine Spiel-Werte).
- Keine Zyklenfestigkeit (Anzahl Auf-/Abbau) für Heat-Set-Einsätze in PLA/PETG gefunden.
- Keine Daten zu 1264 x 900 mm Gesamtraster-Verhalten (Summe der Toleranzen über 5 x 4 Platten) – nicht Teil der Quellen.

---

## Quellenhinweise zur Verlässlichkeit
- Primär: CNC Kitchen (Blog), supermagnete (Produktseiten + FAQ), Bambu PLA Basic TDS (Kopie bei additive-x; PDF-Text lokal extrahiert, Spaltenzuordnung unsicher), Prusa-Produktseiten.
- Sekundär/Community: UAL-CCI-Wiki (Uni-Lab, nicht Bambu selbst), Prusa-Forum-Beitrag von tdk408, Bambu-Forum-Posts (MakerWorld-Post, Nutzermessungen), QIDI-/Printago-/Emrld-Labs-Blogs, Hubs (nur über Suchzusammenfassungen und eine erfolgreich gelesene Seite).
- Mehrere Zahlen (Sculpteo, RS, Hubs Snap-Fit, Gridfinity, Patente, Formlabs) stammen aus Suchzusammenfassungen, nicht aus selbst gelesenen Seiten; im Text als "Suchzusammenfassung" gekennzeichnet.
