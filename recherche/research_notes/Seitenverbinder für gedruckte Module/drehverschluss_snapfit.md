# Drehverschluesse, Viertelturn/Cam-Lock, Bajonett, Snap-Fit und Compliant Mechanisms fuer Kantenverbinder an FDM-Modulplatten (225 x 225 x 6 mm)

Recherchestand 2026-12-05. Hinweis zur Quellenlage: MakerWorld und Printables blockierten den Direktabruf (HTTP 403). Dortige Angaben stammen aus Suchtreffer-Zusammenfassungen und sind unten als solche markiert ("Suchausschnitt"). Hersteller-Spezifikationen mit Zugkraft-Messwerten wurden fuer keinen der gefragten Mechanismen gefunden (siehe Luecken).

## 1. Wie funktionieren Gridfinity-, OpenLOCK-, Cam-Lock- und Bajonett-Verbinder, und welche Masse, Toleranzen und Haltekraefte sind belegt?

### Takeaway
Belegt sind vor allem Konzepte und Toleranz-Faustwerte, kaum Haltekraefte: OpenLOCK nutzt einen separaten, gedruckten Clip in standardisierten Ports (Seiten- und Top-Locking-Pins), Gridfinity-Clip-Baseplates nutzen kleine separate Clips beziehungsweise eine Federraste, und gedruckte Cam-Locks sind Nachbauten metallischer Moebelverbinder fuer Bohrungen in Holzplatten. Fuer reine Zahlen zur Auszugskraft fand sich keine belastbare Quelle.

### Cited Findings
- OpenLOCK basiert auf der 1"-Dungeon-Tile (25,4 mm; 2" = 50,8 mm). Die Tile-Grundflaeche und die Port-Positionen duerfen sich nie aendern; die Kontaktflaeche soll moeglichst buendig sein, um Spalte zu minimieren. Es gibt Seiten-Ports (OpenLOCK-Clips fuer Waende) und Top-Locking-Pins, die von oben in die Basis jeder OpenLOCK-Tile gesteckt werden. — [Printable Scenery, OpenLOCK developer information](https://www.printablescenery.com/2017/04/26/openlock-developer-information/)
- Die Seite nennt keine Toleranzwerte, Clip-Geometrie oder Druckeinstellungen; dafuer verweist sie auf das Template-Pack und das Changelog. — [Printable Scenery](https://www.printablescenery.com/2017/04/26/openlock-developer-information/)
- OpenLOCK-Clips sind laut Drittlisting fuer FDM mit 0,4-mm-Duese und 0,2 mm Schichthoehe ausgelegt und getestet; es gibt "limited tolerance" zwischen Clip und Tile, eingebaute Stuetzen muessen sauber entfernt werden (Suchausschnitt). Clip-Version 5.4 aktuell, PassThru-Clip 5.5 (August 2025). Das 4.0-Changelog nennt eine um 1 mm verkleinerte Eckrundung, damit vier Clips an die 1"-I-Tile passen. — [MyMiniFactory-Listing 29338](https://www.myminifactory.com/object/3d-print-29338), [Printable Scenery Suchtreffer](https://www.printablescenery.com/?p=443558)
- Gridfinity-Spezifikation: 0,25 mm Spalt zwischen Bin und Baseplate-Feld rundum (Suchausschnitt). — [Gridfinity Specification, Printables](https://www.printables.com/model/417152-gridfinity-specification)
- CLICKbase (Gridfinity-Baseplate mit Federraste, buendige Kanten, "easy expansion"): Autor warnt, dass die Federkraft der Raste durch PLA-Kriechen unter Dauerlast dauerhaft nachlaesst; empfohlen PETG, ABS, ASA oder Nylon. Die kleinen Clips, die Baseplates miteinander verbinden, haben diese Einschraenkung laut Autor nicht und werden in PLA+ gedruckt (Suchausschnitt). — [CLICKbase, Printables](https://www.printables.com/model/982173-clickbase-a-no-magnet-latching-gridfinity-baseplat)
- Das Projekt gridfinity-eco schreibt "DO NOT PRINT IN PLA as it will creep and completely lose its springiness in a few days" (Suchausschnitt, Herstellerangabe, keine Messung). — [gridfinity-eco, GitHub](https://github.com/jrymk/gridfinity-eco)
- Ein Tunnel-Baseplate-Autor empfiehlt fuer den Clip 2 Waende, 0 Top/Bottom-Layer, 0 % Infill, also reine Wandpfade (Suchausschnitt). — [Gridfinity Tunnel Baseplate, Thangs](https://thangs.com/designer/joshua.t.corbin/3d-model/Gridfinity%20Tunnel%20Baseplate-859253)
- Kommentare zu Gridfinity-Baseplates: Mit Standardtoleranz sitzen Teile ohne manuelle Nahtplatzierung oft fest; ein weiterer Kommentator skalierte um ca. 0,2 mm hoch, um lockeren Sitz auf fein justiertem Drucker zu beheben (Suchausschnitt, Einzelaussagen). — [Gridfinity Modular Baseplates Kommentare](https://printables.com/model/360046-gridfinity-modular-baseplates/comments)
- openGrid: openConnect-Slots sind 17 x 10,6 mm (MultiConnect: 20 x 20 mm), so dass jeder Slot in eine einzelne 28-mm-Kachel passt. Seit 17.01.2026 ist openConnect die empfohlene Verbindung. Standard-Snap ist 6,8 mm dick (Lite 3,4 mm, in einer Revision 2025 auf 4 mm erhoeht). (Suchausschnitt; Seite nicht abrufbar) — [openConnect, MakerWorld](https://makerworld.com/models/2257440), [openGrid Snap Generator](https://makerworld.com/models/1680432), [openGrid Dual-Sided Snap](https://makerworld.com/models/2448748)
- Gedruckte Cam-Locks/Minifix-Ersatz existieren, z. B. IKEA-artiger Cam-Lock (Build123d-Quelle, MIT-Lizenz), Minifix-Aufnahme fuer 18-mm-Platte mit Bohrungen 4,5 / 8 / 15 mm, Pacofix-kompatibles Teil. Alle richten sich an Holzwerkstoffplatten mit Bohrung, nicht an gedruckte Kanten. Lastwerte wurden nicht verifiziert (Suchausschnitt). — [Printable IKEA-style Cam Lock](https://www.printables.com/model/1475817-printable-ikea-style-cam-lock), [Minifix mount 18 mm](https://makerworld.com/models/2737456)
- Bajonett: ein MakerWorld-Modell nennt als Stellgroessen Bajonett-Durchmesser, Verriegelungstiefe und Anzahl der Verriegelungsnasen (Suchausschnitt). Ein dedizierter FDM-Konstruktionsleitfaden fuer Bajonett oder Viertelturn wurde nicht gefunden. — [MakerWorld 1376395](https://makerworld.com/models/1376395)
- Allgemeine Spielmasse: FDM-Interlocking braucht groessere Toleranz als SLA/SLS. Formlabs: 0,5 mm "necessary tolerance" fuer FDM (ohne separaten FDM-Wert), 0,2 mm fuer SLA/SLS; allgemein 0,2 mm fuer kleine, duenne Teile und bis 0,4 mm fuer groessere, klobige Baugruppen; Mindest-Montagespiel 0,4 mm (Features unter 20 mm2: 0,2 mm). — [Formlabs, Interlocking Joints](https://formlabs.com/blog/how-to-3d-print-interlocking-joints/)
- Hubs: FDM-Nennspiel 0,5 mm, SLA/SLS/MJF 0,3 mm. — [Hubs, Snap-Fit](https://www.hubs.com/knowledge-base/how-design-snap-fit-joints-3d-printing/)
- Fictiv: Spaltregeln 0,2 mm eng, 0,3 mm Snap-Fit, 0,4 mm Gleit-/Schwenkpassung; im 3D-Druck typisch 0,1 bis 0,3 mm je nach Drucker. — [Fictiv](https://www.fictiv.com/articles/how-to-design-snap-fit-components)
- Univ.-Wiki (CCI/UAL): 0 mm Spiel ist auf FDM meist zu eng, vorher Probe drucken. — [CCI Wiki](https://wiki.cci.arts.ac.uk/books/digital-fabrication-lab/page/design-the-clearance-and-tolerance)
- Dovetail-Zugfestigkeit (PLA, University of Galway): C-foermige Verbindung am staerksten, Variante mit 5 mm Halsdicke erreichte 7 MPa Zugfestigkeit und schlug T-Form und Schwalbenschwanz (Suchausschnitt). — [All3DP](https://all3dp.com/4/ditch-the-glue-researchers-find-c-shaped-joints-outperform-dovetails-in-pla-prints/)

### Inferences
- Fuer 225 x 225 x 6 mm Platten ist die Plattendicke der Engpass: ein Cam-Lock im Moebelstil (Bohrung 15 mm, Platte 16 bis 18 mm) passt nicht in 6 mm. Brauchbar waere nur das Prinzip (Drehnocken zieht Zapfen), nicht die Bauteile.
- Die bewaehrte Aufteilung aus Gridfinity/OpenLOCK ist: Platte mit passiven Ports plus kleiner separater Verbinder (Clip/Pin), der in PLA+/PETG separat gedruckt wird. Das haelt die federnden, ermuedungskritischen Teile austauschbar.
- Ein Start-Spiel von 0,2 bis 0,3 mm pro Seite fuer Fuehrungsflaechen und 0,4 mm fuer Gleit-/Dreh-Passungen ist gut belegt; die Zahlen muessen am eigenen Bambu-Drucker per Testkoupon verifiziert werden.

### Gaps
- Keine gemessenen Auszugs-/Haltekraefte fuer OpenLOCK-Clips, Gridfinity-Clips oder openConnect gefunden.
- Keine Original-Spezifikation (Masse/Toleranz) fuer den OpenLOCK-Clip abrufbar (Template-Pack nicht zugaenglich).
- Kein belastbarer Konstruktionsleitfaden mit Zahlen fuer gedruckte Bajonett-/Viertelturn-Verbinder; kein gedrucktes Viertelturn-Bodenplatten-System gefunden (nur Spritzguss-Patente, ohne 3D-Druck-Bezug).
- Funktionsweise von openConnect (Einsteckrichtung, Rastgeometrie) nicht verifiziert, da Seite 403.

## 2. Snap-Fit/Compliant Mechanisms in FDM: Auslegung, zulaessige Dehnung PLA vs PETG, Ermuedung, Kriechen, Druckrichtung, Bruchrisiko, Haltbarkeit

### Takeaway
Quellen sind uneinheitlich: Dehnungs-Grenzwerte fuer PLA reichen von ca. 1 % (10 bis 15 % der Bruchdehnung) bis 4 bis 8 % (Fictiv-Tabelle). Einig sind sich die Quellen bei drei Punkten: Federbalken liegt in der XY-Ebene, PETG ist fuer dauerbelastete Rasten besser als PLA, und PLA kriecht bei Dauerverformung.

### Cited Findings
- Bruchdehnung laut Hackaday-Artikel (Video "Engineers Grow"): PLA 8 %, ABS 10 %, PETG 24 %, Nylon 100 %. Empfohlen wird, auf nur 10 bis 15 % davon auszulegen. Das ergibt rechnerisch (eigene Rechnung, nicht aus dem Artikel) PLA ca. 0,8 bis 1,2 %, PETG ca. 2,4 bis 3,6 %. Teil verformt sich bleibend lange vor der Bruchdehnung. Zu duenn gemacht, brach der Snap trotzdem. — [Hackaday](https://hackaday.com/2022/11/11/oh-snap-3d-printing-snapping-parts-without-breakage)
- Fictiv-Tabelle zulaessiger Dehnung: PLA 4 bis 8 %, ABS 7 %, Nylon 4 bis 15 %; PETG nicht gelistet. Formel eps_max = 1,5 * t * Y / (L^2 * Q) (t Dicke, Y Auslenkung, L Laenge, Q Verstaerkungsfaktor). Q = 1 bei einfachem Gehaeuse. Fuer Z-Achsen-Federn Dehnung um 50 % reduzieren. Ermuedung typisch bei "hunderten, wenn nicht tausenden" Zyklen. — [Fictiv](https://www.fictiv.com/articles/how-to-design-snap-fit-components)
- Der Widerspruch (PLA 4 bis 8 % Fictiv vs. ca. 1 % Hackaday) ist ungeklaert; Fictiv-Werte stammen aus einer allgemeinen Kunststofftabelle, nicht aus FDM-Messungen. Die Fictiv-Zahl ist daher fuer FDM-PLA wahrscheinlich zu optimistisch (Einschaetzung, nicht belegt).
- Z-Achsen-Federn: Bruchdehnung um 50 % und Zugfestigkeit um 20 bis 30 % reduziert; Auslegung zulaessiger Spannung/Dehnung um 50 % senken; Federbalken in der XY-Ebene drucken. — [Core77](https://www.core77.com/posts/65318/how-to-design-snap-fit-components)
- Hubs: Federbalken nicht in Z-Richtung bauen (Schichthaftung/Anisotropie); Fillet am Fuss mindestens 0,5 x Basisdicke; Mindestbreite Clip 5 mm; FDM-Material: ABS, Nylon, TPU; PETG/ABS/Nylon bevorzugt, PLA weniger geeignet. Keine Zahlen zu Federlaenge oder Zyklen ("viele Male" bei richtiger Auslegung). — [Hubs](https://www.hubs.com/knowledge-base/how-design-snap-fit-joints-3d-printing/)
- Schlankheit: Suchausschnitt nennt Start-Verhaeltnis Laenge:Dicke 8:1 bis 10:1 fuer PLA und 5:1 bis 8:1 fuer PETG; die Quelle ist ein dev.to-Beitrag, der als nicht verifiziert gilt. Dort ebenfalls unbelegte von-Mises-Werte 30 MPa (PLA)/40 MPa (PETG). — [DEV Community](https://dev.to/samchenreviews/how-to-design-snap-fit-joints-for-3d-printing-2jo6) (schwache Quelle)
- Verjuengung: MIT-Leitfaden laut Suchausschnitt: konstanter Querschnitt braucht 17 % mehr Material und hat 46 % hoehere Dehnung als das Optimum. — [MIT Plastic Snap-fit design](https://fab.cba.mit.edu/classes/S62.12/people/vernelle.noel/Plastic_Snap_fit_design.pdf)
- PLA-Kriechen im Praxisfall: CLICKbase und gridfinity-eco (s. Frage 1) beschreiben Federverlust von PLA unter Dauerlast ("in a few days", Herstellerangabe). Bambu-Forum: U-foermige PLA-Kabelclips verformten sich und wurden zu locker; ein Kommentator beschreibt PLA als zunaechst weniger verformend, dann zunehmend kriechend, mehr als PETG. — [Bambu Lab Forum](https://forum.bambulab.com/t/pla-vs-petg-hf-deformation-under-load/212834)
- Ultimaker-Forum: PLA-Snap-Fits halten anfangs, werden dann haerter/sproeder und brechen; PETG kriecht weniger, "wie jedes Plastik gibt es Kriechen". — [Ultimaker Community](https://community.ultimaker.com/topic/32790-choosing-material-for-3d-printing-cmm-inspection-fixtures/)
- Bambu-Forum (Suchausschnitt): PETG-Clips brechen wie ein massives Stueck, PLA-Clips bogen sich ohne zu reissen; ein anderer Nutzer: PLA und PETG-Clips versagten schnell bei wiederholtem Ziehen. Die Aussagen sind widerspruechlich und Einzelfaelle. — [Suchtreffer Bambu Lab Forum](https://forum.bambulab.com/t/filament-clip-heads-up/172559)
- PLA-Kriechstudie (Polymers 2020, ASTM D2990, 39 Laeufe): Kriechrate haengt signifikant an Schichthoehe, Infill-Anteil und Infill-Muster; Optimum laut Abstract: Hexagon-Muster, 0,1 mm Schichthoehe, 100 % Infill. Zahlenwerte zu Spannungen/Dauer nicht auslesbar. — [Aston/Polymers 2020](https://publications.aston.ac.uk/id/eprint/43316/1/polymers_12_02962_v2.pdf)
- Spannungsrelaxation FDM-PLA wurde unter drei Dehnungsniveaus untersucht (Univ. Neapel, 2022); keine Retention-Force-Zahlen fuer Snap-Fits. — [PMC9147248](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9147248/)
- OpenLOCK-Forum: Zentrale Posts des Drei-Port-Systems brachen in ca. 25 % der Faelle beim ersten Einstecken eines Clips (Material nicht genannt). — [Printable Scenery Forum, Suchtreffer](https://www.printablescenery.com/forums/topic/springy-clip-caps/)
- MakerWorld-Dovetail mit Snap-Fit: Listing warnt, in PLA werde die Funktion nicht gehen und der Zapfen wahrscheinlich brechen (Suchausschnitt). — [Self-locking Dovetail](https://makerworld.com/en/models/2330757-self-locking-dovetail)
- Wandanzahl wirkt direkt auf die Rast-Steifigkeit (Qidi-Hersteller-Blog, Marketingquelle). — [Qidi](https://qidi3d.com/en-br/blogs/print-lab/best-filament-snap-fit-clips-nylon-tpu)

### Inferences
- Fuer eine Platten-Rast, die dauernd eingerastet bleibt (Raster als Dauerbau), gilt: Kriechen ist kritischer als Bruch. Einrast-Zustand sollte Federn im entspannten oder nur gering gespannten Zustand lassen (Rast = Formschluss, nicht Federkraft), dann ist PLA-Kriechen weniger relevant.
- Ein Federbalken von nur 6 mm Plattendicke laesst eine in der Plattenebene (XY) liegende, mit 0,4-mm-Duese gedruckte Feder zu; hier ist die Laenge in der Plattenebene verfuegbar, also lange, verjuengte Balken moeglich, was die Dehnung senkt (Formel: eps ~ t/L^2).
- Konservative Auslegung PETG: 2 bis 3 % Dehnung; PLA: nicht ueber ca. 1 % fuer wiederholtes Einrasten (nach Hackaday-Regel), bei Z-orientierten Federn halbieren. Vor Serie Testkoupons ueber z. B. 50 bis 100 Zyklen drucken.

### Gaps
- Keine gemessenen Zyklenzahlen bis Bruch fuer gedruckte PLA-/PETG-Biegebalken gefunden (CNC-Kitchen-/Teaching-Tech-Daten wurden nicht gefunden; Suchen lieferten sie nicht).
- Keine quantifizierten Retention-Force-Verluste ueber Wochen fuer PLA oder PETG.
- Allowable-Strain fuer PETG nicht in einer Tabelle belegt (nur Bruchdehnung 24 % x Faktor).
- Fictiv-Werte vs. Hackaday-Werte nicht aufgeloest; Herkunft der Fictiv-Tabelle unklar.

## 3. Wie wird Hoehenversatz (Koplanaritaet) und Seitenversatz verhindert, und welche Designs haben einen definierten Anschlag?

### Takeaway
Belegt ist nur das Prinzip aus OpenLOCK/Gridfinity: gemeinsame, nie veraenderte Footprint- und Port-Position sowie buendige Kontaktflaeche. Konkrete Messwerte zu Hoehenversatz gedruckter Seitenverbinder fehlen.

### Cited Findings
- OpenLOCK: Tile-Footprint und Port-Position bleiben fest; Kontaktflaeche so buendig wie moeglich, um Spalte zu minimieren. — [Printable Scenery](https://www.printablescenery.com/2017/04/26/openlock-developer-information/)
- CLICKbase wirbt mit "all flush edges" und "very rigid" bei einfacher Erweiterung (Titel/Beschreibung, Suchausschnitt); Clips verbinden Baseplates. — [CLICKbase](https://www.printables.com/model/982173-clickbase-a-no-magnet-latching-gridfinity-baseplat)
- Gridfinity-Baseplates geben die Hoehe ueber die Bin-Aufnahme vor (0,25 mm Spalt je Seite). — [Gridfinity Specification](https://www.printables.com/model/417152-gridfinity-specification)
- openGrid: Boards, die 3 bis 4 mm von der Wand abstehen, flexen beim Snap-Einbau, vor allem mit engeren Snaps (Support-Tool existiert); Hinweis auf Flex bei duennen Platten. — [openGrid Snap Generator](https://makerworld.com/models/1680432)
- Zu Dovetail-Verbindern in PLA: C-Form staerker als T und Schwalbenschwanz (7 MPa bei 5 mm Halsdicke), Verbinder mit Z-Anschlag nicht ausgewertet. — [All3DP](https://all3dp.com/4/ditch-the-glue-researchers-find-c-shaped-joints-outperform-dovetails-in-pla-prints/)

### Inferences
- Koplanaritaet laesst sich konstruktiv nur ueber Formschluss in Z erzielen: Anschlagflaechen (Schulter/Stufe) am Verbinder, die auf einer Plattenflaeche aufliegen, und ein Zapfen-Loch-Paar mit enger Fuehrung (ca. 0,2 mm). Spielfreie Rast statt Federkraft verhindert Wackeln, aber FDM-Elefantenfuss und Dickenstreuung erzeugen weiter Versatz im Zehntelmillimeterbereich (Einschaetzung).
- Bei 6 mm Plattendicke ist eine einseitige Schulter auf Ober- und Unterseite (zwei Anschlaege) sicherer als nur ein Anschlag.

### Gaps
- Keine Messwerte (mm) zu Hoehenversatz zwischen gedruckten Kacheln mit Verbindern.
- Keine Quelle, die Anschlagdesigns fuer duenne (6 mm) Platten beschreibt.

## 4. Lassen sich Seitenverbinder senkrecht von oben/unten montieren, damit ein Raster von innen heraus aufgebaut werden kann?

### Takeaway
Ja, als konzeptionelle Familie belegt: OpenLOCK (Top-Locking-Pins) und die separaten Clips der Gridfinity-Baseplates werden senkrecht eingesetzt; openConnect/openGrid verbindet Boards per eingelegtem Verbinder. Ein Viertelturn-Verbinder fuer Platten mit nachgewiesener Praxis wurde nicht gefunden.

### Cited Findings
- OpenLOCK hat Top-Locking-Pins, die in die Basis jeder OpenLOCK-Tile eingesetzt werden. — [Printable Scenery](https://www.printablescenery.com/2017/04/26/openlock-developer-information/)
- Gridfinity-Baseplates werden mit kleinen separaten Clips verbunden (Hersteller: in PLA+ gedruckt, ohne Kriechprobleme). — [CLICKbase](https://www.printables.com/model/982173-clickbase-a-no-magnet-latching-gridfinity-baseplat)
- MakerWorld "Omega"-Connector: gerundetes Hinterschnitt-Profil mit zwei Montagearten, einer davon Schienen-/Dovetail-Modus (verschiebend). Snap-Modus nicht naeher beschrieben. — [Omega Connector Kit](https://makerworld.com/models/2229922)
- Self-locking Dovetail (MakerWorld): Snap-Fit-Dovetail, in PLA laut Listing riskant (Zapfen bricht wahrscheinlich). — [MakerWorld](https://makerworld.com/en/models/2330757-self-locking-dovetail)
- Spritzguss-Bodenplatten (Patente) arbeiten teils mit Auf-/Abheben zum Loesen: "urging one tile upwardly" loest die Raste; eine Patent-Variante nutzt Einsteck-Bewegung in Gegenrichtung zum Loesen. Keine 3D-Druck-Bezuege. — [US 8006443 u. a.](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8006443)

### Inferences
- Raster von innen nach aussen: Ein separater "Doppelverbinder" (Schmetterling/Clip), der senkrecht in zwei benachbarte Taschen gedrueckt wird und per Rast haelt, erfuellt die Anforderung; die Platten selbst bleiben passiv und stoerfrei. Bei Dreh-Variante (Viertelturn) ist die Konstruktion zweiteilig: Pin faellt senkrecht in Schluesselloch, Drehung um 90 Grad verriegelt, Rast haelt die Stellung. Das ist eine Ableitung, keine gefundene Praxis.
- Bei 6 mm Dicke bleibt wenig Hoehe fuer einen Hinterschnitt; eine liegende Tasche im Kantenbereich (bezogen auf XY) mit Verbinder, der die ganze Plattendicke nutzt, ist wahrscheinlicher als ein Bajonett in Z.

### Gaps
- Kein belegtes gedrucktes Viertelturn-/Bajonett-Panelsystem fuer 6-mm-Platten gefunden.
- Keine Quelle zur Reihenfolge-Unabhaengigkeit (Aufbau von innen) bei Rasterbau; nur Konzeptableitung.

## 5. Welche Verriegelungen sind einteilig mit der Platte druckbar (print-in-place, captive) und ohne Stuetzen?

### Takeaway
Einteilig gedruckte Biegebalken-Rasten und captive Teile sind prinzipiell moeglich, aber FDM-Zahlen zu print-in-place-Spalten sind schwach belegt: Formlabs nennt 0,2 mm fuer Ringe, FDM braucht mehr.

### Cited Findings
- Print-in-place-Gelenke: mindestens 0,2 mm Abstand zwischen ineinandergreifenden Ringen (Formlabs, SLS/Resin-Kontext); FDM benoetigt groessere Toleranzen als SLA/SLS. — [Formlabs](https://formlabs.com/blog/how-to-3d-print-interlocking-joints/)
- OpenLOCK-Clip wird laut Listing mit eingebauten Stuetzen gedruckt (FDM, 0,2 mm Schicht); Stuetzen muessen entfernt werden. — [MyMiniFactory 29338](https://www.myminifactory.com/object/3d-print-29338)
- Hubs: FDM-Nennspiel 0,5 mm, Mindestbreite Rast 5 mm. — [Hubs](https://www.hubs.com/knowledge-base/how-design-snap-fit-joints-3d-printing/)
- Federbalken in der Plattenebene (XY) drucken; Z-Federn sind schwaecher. — [Core77](https://www.core77.com/posts/65318/how-to-design-snap-fit-components)
- Gridfinity-Clip: nur Wandpfade (2 Waende, 0 Top/Bottom, 0 % Infill), also reine Perimeter-Struktur, zur Kraftfuehrung. — [Thangs](https://thangs.com/designer/joshua.t.corbin/3d-model/Gridfinity%20Tunnel%20Baseplate-859253)

### Inferences
- Eine einteilige Rastzunge, die in der Plattenebene liegt und durch einen Schlitz (mindestens 0,4 bis 0,5 mm) freigeschnitten wird, laesst sich ohne Stuetzen drucken; ein Hinterschnitt in Z (Haken zeigt nach oben/unten) braucht bei Hubs-Logik entweder Stuetzen oder 45-Grad-Flanken (allgemeine FDM-Regel, hier nicht zitiert).
- Fuer die Haltbarkeit ist ein separat gedruckter, austauschbarer Verbinder sicherer als eine einteilige Rastzunge am Plattenrand (Rand bricht = Platte weg).

### Gaps
- Kein belegtes, getestetes einteiliges Raststueck fuer FDM-Platten dieser Groesse mit Zahlen.
- Keine verifizierte Mindest-Spaltweite fuer print-in-place auf Bambu-Druckern in PLA/PETG gefunden.

## 6. Typische Ausfaelle (Spiel nach Gebrauch, Kriechen unter Last, Brueche) aus Erfahrungsberichten

### Takeaway
Haeufigste berichtete Ausfaelle: Kriechen/Federverlust bei PLA-Rasten unter Dauerlast, Sprödbruch von PLA-Haken und -Zapfen, Bruch beim ersten Einstecken bei zu duennen Posts, Verklemmen durch zu enge Toleranz.

### Cited Findings
- Federverlust von PLA unter Dauerlast bei CLICKbase und gridfinity-eco (s. Frage 2). — [CLICKbase](https://www.printables.com/model/982173-clickbase-a-no-magnet-latching-gridfinity-baseplat), [gridfinity-eco](https://github.com/jrymk/gridfinity-eco)
- U-Kabelclips aus PLA verformten sich und wurden locker. — [Bambu Lab Forum](https://forum.bambulab.com/t/pla-vs-petg-hf-deformation-under-load/212834)
- PLA-Snap-Fits werden mit der Zeit harter und sproeder und brechen (Ultimaker-Forumsbeitrag, Einzelmeinung). — [Ultimaker Community](https://community.ultimaker.com/topic/32790-choosing-material-for-3d-printing-cmm-inspection-fixtures/)
- Hackaday-Kommentar: PLA nimmt Feuchte auf und wird dadurch sproeder, verformt sich bei Biegespannung staerker als PETG/ABS (Leserkommentar, nicht belegt). — [Hackaday](https://hackaday.com/2022/11/11/oh-snap-3d-printing-snapping-parts-without-breakage)
- OpenLOCK Drei-Port: zentrale Posts brachen ca. 25 % beim ersten Einstecken. — [Printable Scenery Forum](https://www.printablescenery.com/forums/topic/springy-clip-caps/)
- Self-locking Dovetail in PLA: Zapfen bricht wahrscheinlich (Herstellerwarnung). — [MakerWorld](https://makerworld.com/en/models/2330757-self-locking-dovetail)
- Gridfinity-Kommentare: Teile klemmen bei Standardtoleranz oder sind bei feinem Drucker locker (Einzelmeldungen). — [Gridfinity Modular Baseplates Kommentare](https://printables.com/model/360046-gridfinity-modular-baseplates/comments)
- Fictiv: Ermuedung typisch nach hunderten bis tausenden Zyklen. — [Fictiv](https://www.fictiv.com/articles/how-to-design-snap-fit-components)
- Schichttrennung: Rastzungen reissen zwischen den Schichten, wenn sie in Z gebaut werden (Hubs, Core77 s. o.); ein Spezialbeitrag "why PLA snap-fit clips crack between layers" existiert, wurde nicht ausgewertet. — [GoodPrints3D](https://www.goodprints3d.com/blogs/3d/why-do-pla-snap-fit-clips-crack-between-layers-and-what-should-you-change-first)

### Inferences
- Fuer ein Dauer-Raster aus 225-mm-Platten sind Kriechen und Verklemmen (Toleranz) die wahrscheinlicheren Probleme, nicht Ermuedungsbruch, solange selten demontiert wird.
- Material: PETG fuer federnde Teile; PLA nur fuer starre Anschlagteile oder Formschluss-Rasten ohne Vorspannung.

### Gaps
- Keine Reddit-Threads (r/functionalprint, r/3Dprinting) direkt abgerufen; die Fehlerbilder stammen aus Herstellerlistings und einzelnen Foren.
- Keine Zyklenzaehlung oder Quote, wie viele Verbindungen nach n Montagen ausfallen.
- Prusa Knowledge Base, Protolabs/Stratasys-Leitfaeden, CNC Kitchen, Teaching Tech und Slant 3D wurden nicht ausgewertet (nicht gefunden bzw. Budget erschoepft).
