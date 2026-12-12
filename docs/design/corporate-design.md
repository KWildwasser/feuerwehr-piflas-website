# Corporate Design – Feuerwehr Piflas (Website)

Stand: 04.12.2026 (Buttons ergänzt) · Quelle: Briefpapier des Vereins (Logo), Grafiken des Vereins vom 30.11.2026 (Logos, Balken, Flyer zum Jubiläum) und Demo v5 (freigegebene Gestaltung, Lastenheft N-08)

Hinweis: Das Briefpapier selbst (Word-Datei) enthält nur Grafik und keinen Text und lässt sich deshalb nicht als Projektdokument hochladen. Das Logo ist hier beschrieben. Die Logo-Dateien liegen im Backup unter `assets/logo.svg`, `assets/logo-weiss.svg` und als PNG unter `assets/logo-png/`, das Briefpapier unter `assets/briefpapier.docx`.

## Logo

- Schriftzug „FEUERWEHR PIFLAS“ in Stencil-/Used-Look, zweizeilig, mit dynamischem Balken links vor „PIFLAS“.
- **Einzeilig** (Variante C, gewählt am 08.12.2026, noch nicht auf der Website eingesetzt): „FEUERWEHR PIFLAS“ in einer Zeile, ohne Balken – dieselben Buchstabenformen, nur nebeneinander gesetzt. Dateien: `assets/logo-einzeilig.svg` (rot) und `assets/logo-einzeilig-weiss.svg`.
- Varianten:
  - **Rot auf Weiß:** Standard auf hellen Flächen.
  - **Weiß auf Rot:** Kopfzeile, Bühne, Instagram-Grafiken.
- Schutzraum rundum mindestens die Höhe des Balkens. Nicht verzerren, nicht umfärben, keine Schatten.
- Auf Fotos nur auf ruhigen, dunklen Bereichen oder mit roter Fläche dahinter.
- Das Signet der Bayerischen Feuerwehren nur gemäß den Nutzungsregeln des LFV.

## Grafiken des Vereins (30.11.2026)

- **Logos** rot (#C50E1F), grau (#4B4B4D) und weiß als SVG. Der Schriftzug ist darin als Text in der Schrift „Capture it“ gespeichert, nicht als Form. Ohne diese Schrift erscheint er falsch. Für die Website deshalb weiter `assets/logo.svg` (in Formen umgewandelt) nutzen, bis die neuen Logos mit „Text in Pfade umwandeln“ vorliegen.
- **Balken:** `assets/grafiken/balken-design-ff-piflas.svg` (Used-Look) und `assets/grafiken/balken-schraeg.svg` (schlichter schräger Balken). Einsatz als Schmuck über Überschriften, in der Bühne und im Jubiläumsbereich, immer `aria-hidden`. Die Demo färbt sie über `currentColor` im Website-Rot.
- **Buttons (N-08, N-14):** Alle Buttons haben die Form des schrägen Balkens (`balken-schraeg.svg`, 20,6°), die Schrift bleibt gerade. Wichtige Buttons und Hervorhebungen zeigen links die ganze Grafik `balken-design-ff-piflas.svg` und sind nach rechts als rotes Parallelogramm verlängert; darauf steht der Text.
- **Regeln für die Balken-Grafik (N-14):** Sie gehört zur Corporate Identity (Kleidung, Fahrzeuge) und wird **nie gestaucht, abgeschnitten oder verändert** (Seitenverhältnis 298,7 : 44,2). Rote Balken mit Fransen **nur für Buttons**, nicht für andere Elemente (Jahreszahlen im goldenen Rahmen, Etiketten). Alle Balken sind gleich hoch (48 px). **Grundregel:** Fransen links, direkt danach der Text, rot bis zum rechten Bildschirmrand; die Fransen beginnen ein Viertel der Inhaltsbreite rechts von der linken Textkante (Balken reicht etwa drei Viertel nach links). Fehlt der Platz, rückt der Balken nach links, bis der Text 16 px vor dem Rand endet; am Handy steht der Text auf dem glatten Ende der Grafik. Einzige Ausnahme: Balken „Mitgliederbereich“ auf der Anmeldeseite (kein Button).
- **Anmeldeseite (N-15):** Foto vom Gerätehaus links (am Handy oben), rechts Logo, Balken „Mitgliederbereich“ (Fransen links, rot bis über den rechten Bildschirmrand) und Anmeldeformular; keine Sprachauswahl.
- **Jubiläum 2027:** Flyer „Save the Date“ und „Piflaser-Kuppel-Cup“ mit Schriftzug „125 Jahre Freiwillige Feuerwehr Piflas“. Die Flyer selbst liegen nicht im Repository (historisches Foto mit erkennbaren Personen, Signet der Bayerischen Feuerwehren).

## Website-Icon (05.12.2026)

- „FP“ aus den Buchstaben F (FEUERWEHR) und P (PIFLAS) des Logos, unverändert ausgeschnitten: F und P weiß auf Vereinsrot (#C50E1F), abgerundetes Quadrat (Variante A, festgelegt am 06.12.2026). Datei: `assets/icon/icon-fp-a-512.png`. Im Theme als Standard-Icon hinterlegt, im Backend jederzeit austauschbar (Website-Icon).
- Die Flyer zum Festjahr werden auf der WordPress-Seite gezeigt, aber nicht ins öffentliche Repository und die öffentliche Demo übernommen, solange die Rechte am historischen Foto und die Nutzung des Signets nicht geklärt sind.

## Farben

**Vereinsfarben (Corporate Identity, vom Verein festgelegt am 05.12.2026)**

| Name | RGB | Hex | Einsatz |
|---|---|---|---|
| Rot | 197 / 14 / 31 | **#C50E1F** | Hauptfarbe: Buttons, Balken, Hervorhebungen, Notruf. Weiß auf Rot hat etwa 6 : 1 Kontrast (WCAG AA auch für normale Schrift) |
| Gelb | 238 / 229 / 68 | **#EEE544** | Akzentfläche, nur mit dunkler Schrift (Tinte); als Schrift auf Weiß nicht lesbar (Kontrast etwa 1,2 : 1). Einsatz auf der Website noch offen |
| Grau | 75 / 75 / 77 | **#4B4B4D** | Nebentext, graue Logo-Variante |

**Ergänzende Website-Farben (aus der Demo, keine Vereinsfarben)**

| Name | Wert | Einsatz |
|---|---|---|
| Rot dunkel | #A51214 | Hover, kleiner roter Text auf Weiß |
| Tinte | #1F2328 | Fließtext, dunkle Flächen |
| Grau 2 | #5B6168 | Bildunterschriften, Metadaten |
| Hell | #F4F3F0 | Hintergründe von Karten und Abschnitten |
| Linie | #E4E2DD | Trennlinien, Rahmen |
| Gold (Jubiläum) | #C99A2E | Rahmen des Jubiläumsbereichs (Demo); ob es durch das Vereins-Gelb ersetzt wird, ist offen |

Kontraste nach WCAG 2.2 AA (N-02) werden in der Testsuite geprüft. Die Logo-Datei aus dem Briefpapier (`assets/logo.svg`) hat noch das frühere Rot #CD1719; sie wird nicht umgefärbt, sondern durch die Logo-Dateien mit Pfaden im Vereinsrot ersetzt, sobald sie vorliegen.

## Schrift

- **Roboto** für Text, **Roboto Condensed** (fett) für Überschriften.
- Beide selbst gehostet, keine Google Fonts (N-01, L-09).
- Lizenz: SIL Open Font License.

## Gestaltungsprinzipien (aus der Demo)

- **Mobile first** ab 360 px, Tippziele mindestens 44 px, keine seitlichen Scrollbalken, lange Wörter brechen um (N-03).
- **Große Fotos** von Übungen und Vereinsleben als Blickfang. Keine erkennbaren Einsatzbetroffenen, Kennzeichen oder Adressen. Wo möglich ganz unterschiedliche Leute zeigen (N-13).
- **Stil 6 „Dezent + Magazin“** (Lastenheft N-17, 12.12.2026): Listen wie Aktuelles, Einsätze und Festjahr randlos wie ein Magazin – keine Kästen, oben eine 1-px-Linie in Textfarbe, feine senkrechte Linien (#d0d7de) zwischen gleich breiten Spalten, Bilder 4:3. Alles andere hat einheitlich **4 px Ecken** (`--ffp-radius`), auch im Mitgliederbereich. Die roten Fransenbalken (N-14) und Kreise bleiben, wie sie sind.
- **Notruf 112** immer gut sichtbar (Startseite): Feld im Vereinsrot, 112 und Text weiß, die Balken-Grafik hell und gedreht als Wasserzeichen oben rechts (im Seitenverhältnis, nicht gestaucht).
- **Ein Hauptaufruf je Abschnitt**, „Mitmachen“ und „Fördermitglied werden“ prominent.
- **Ansprache** durchgehend in Du-Form, kurze Sätze; alle gleichermaßen (N-09, N-13).

## Offene Punkte

- [ ] Jubiläums-Schriftzug „125 Jahre“ als eigene Vektordatei (mit Pfaden)
- [ ] Logos mit in Pfade umgewandelter Schrift („Capture it“) und Lizenz der Schrift klären
- [ ] Offizielles Rot: #C50E1F oder #C50E1F?
- [ ] Schriften der Flyer (Namen, Lizenz zum Selbst-Hosten) – sonst bleibt Roboto
- [ ] Rechte am historischen Foto „Festzug“ (Save-the-Date)
- [ ] Nutzungsregeln für das Signet der Bayerischen Feuerwehren prüfen
