# Lastenheft & Umsetzungsplan – Webpräsenz Feuerwehr Piflas

11.12.2026 · Korbinian · Version 1.71 (WordPress) · Referenz: Demo v47 und Handbuch 1.47

## 0. Auf einen Blick

- **Was:** Neue Website für www.feuerwehr-piflas.de. Ausgewählte Mitglieder pflegen sie mit eigenen Konten.
- **Automatisch:** Einsätze und nicht-private Termine kommen aus DIVERA 24/7. Freigegebene Beiträge gehen auf Wunsch auf Instagram.
- **Lernen:** Jeden Monat ein Thema mit kurzem Test für alle Aktiven – so einfach und einladend gestaltet, dass man es gern macht (2.12, 2.13). Die Kommandanten planen die Themen und sehen den Lernstand.
- **Technik:** WordPress auf dem bestehenden Hosting, ein eigenes Theme und ein eigenes Plugin. Beides baut Claude Code nach diesem Lastenheft.
- **Leitprinzip:** Ehrenamtliche ohne IT-Kenntnisse können die Seite auch in Jahren noch betreuen (2.11).
- **Vorhanden:**
  - Übergangsseite
  - Klickbare Demo v17 mit Testsuite (738 Prüfungen) und Sicherheitstests (68 Prüfungen), öffentlich auf GitHub Pages
  - Anleitung „Schnittstellen reparieren“ für die Technik (A-12)
  - Handbuch für den Mitgliederbereich
  - Backup-Paket
- **Wichtigste offene Entscheidung:** Wer betreut die Seite, und in welcher Betriebsvariante (4.3)?

## 1. Ausgangslage & Ziele

**Ist-Zustand (November 2026)**

- feuerwehr-piflas.de zeigt nur noch „Homepage wird neu gestaltet“. Alte Joomla-Seiten sind teils noch erreichbar.
- Betreiber ist der Feuerwehr Piflas e.V. (VR 1115, AG Landshut). Die Satzung (Fassung „final“, § 18 noch ohne Datum) nennt den Verein „Freiwillige Feuerwehr Piflas e.V.“ (§ 1). Welcher Name im Vereinsregister steht, ist offen (Abschnitt 5).
- Grundlage für Verein, Mitgliedschaft und Vorstandschaft ist die Satzung. Sie steht nicht im Repository; dieses Lastenheft nennt die Paragrafen.
- Die Freiwillige Feuerwehr Piflas ist eine Ortsfeuerwehr des Marktes Ergolding. Partnerfeuerwehren sind Ergolding (www.ff-ergolding.de) und Oberglaim (oberglaim.feuerwehren.bayern).
- Etwa 70 Mitglieder, davon gut 50 aktiv.
- Fuhrpark: Wechsellader mit Kran (36/1), zwei Löschfahrzeuge, 56/1, Mannschaftstransporter 11/1 und Anhänger.
- Aktiver Kanal ist heute Instagram @feuerwehrpiflas.
- 2027 feiert die Feuerwehr 125 Jahre (Gründung 1902, bestätigt durch das Save-the-Date des Vereins).

**Ziele**

1. Bürgerinnen und Bürger informieren und Nachwuchs gewinnen – alle sind willkommen. „Mitmachen“ ist so einfach wie möglich.
2. Mitglieder pflegen Inhalte selbst. Die Admins laden sie ein und vergeben Rechte.
3. Einsätze und Termine kommen automatisch. Einsätze werden per Klick am Handy freigegeben.
4. Rechtssicher nach Feuerwehrgesetz, Datenschutz und Persönlichkeitsrechten.
5. Keine höheren laufenden Kosten als heute.
6. Dauerhaft wartbar durch Ehrenamtliche.
7. Alle Aktiven bilden sich selbständig und regelmäßig fort. Die Kommandanten behalten langfristig den Überblick über den Wissensstand (2.12).

**Grundsätze:** Durchgehend Du-Form, alle gleichermaßen angesprochen (N-13), einfache Sprache, alles am Handy bedienbar, nichts, was Einsatzbetroffene erkennbar macht.

## 2. Funktionale Anforderungen

Priorität: **Muss** = zum Go-live, **Soll** = kurz danach, **Kann** = später. Claude Code nennt die IDs in Branches, Tests und Pull Requests.

### 2.1 Seiten & Navigation

| ID | Bereich | Inhalt | Prio |
| --- | --- | --- | --- |
| F-01 | Startseite | Von oben nach unten: (1) Bühne mit Foto und dem Balken „Mitmachen“ (Fransen links, rot durchgehend bis zum rechten Bildschirmrand wie auf der Anmeldeseite, N-14); am Rechner unter Text und Foto, am Handy direkt unter dem Text. „Fördermitglied werden“ steht auf der Seite „Mitmachen“ und im Mitmach-Bereich, nicht in der Bühne. Die Überschrift der Bühne wird nicht getrennt (keine automatische Worttrennung). (2) Notruf 112, darunter 14 Tage vor Warntag oder Probealarm ein Hinweis (C-07). (3) Jubiläumsbereich, nur im Festjahr (J-02). (4) Hervorgehobener Beitrag als Banner über die volle Breite, nur wenn einer eingestellt ist (B-30). (5) Nächste 3 Termine und letzte 3 Einsätze. (6) „Aus dem Vereinsleben“: 3 Foto-Kacheln mit Link zum Beitrag. (7) Mitmach-Bereich (F-06). (8) Bürgertipp oder Sonderhinweis (C-04). (9) Instagram-Vorschau (I-01). Keine Fahrzeugdaten. | Muss |
| F-02 | Aktuelles | Beiträge als Liste mit Foto, filterbar nach Kategorie; zuerst die neuesten 6, weitere mit „Weitere Berichte laden“. Beitragsseite mit Titelbild, Text und Galerie. | Muss |
| F-03 | Einsätze | Liste der neuesten drei Jahre als Knöpfe, ältere Jahre über eine Auswahl; filterbar nach Einsatzart; je 20 Einsätze, weitere mit „Weitere Einsätze anzeigen“. Detail mit Einsatzart, Ort (Ortsteil bzw. bei überörtlichen Einsätzen die Gemeinde), gerundeter Uhrzeit, Fahrzeugen, Kurzbericht und Fotos. Keine Einsatzzahlen und keine Jahresstatistik (D-07). | Muss |
| F-04 | Termine | Nicht-private DIVERA-Termine (D-05) und im Mitgliederbereich gepflegte Termine (B-35) mit Kategorien. Jubiläumstermine gekennzeichnet. „Vormerken“ je Termin als Kalenderdatei (.ics) und Kalender-Abo. | Muss |
| F-05 | Fahrzeuge & Technik | Neuestes Fahrzeug hervorgehoben. Je Fahrzeug eine Karte mit Foto, Funkrufname, Typ und Kurzbeschreibung. Geräte und Ausrüstung sind zurzeit deaktiviert (B-21). Alle Angaben und Fotos im Backend pflegbar (B-21). | Muss |
| F-06 | Mitmachen | Formular ganz oben (Name, Telefon oder E-Mail, Interesse, Datenschutz-Häkchen) mit Hinweis für unter 16-Jährige. Kurzform des Formulars auf der Startseite. Dazu der nächste Übungsabend und Wege zu Jugendfeuerwehr und Fördermitgliedschaft. Anfragen gehen per E-Mail an eine im System-Bereich hinterlegte Adresse (Werkzeuge → Feuerwehr Piflas; ohne Eintrag die Admin-Adresse, die Prüfliste erinnert daran). Die Website speichert sie nicht dauerhaft; sie zählt nur anonym Monat, Interesse und Formular für „Nachwuchs“ (B-36). Spamschutz ohne Drittanbieter (kein reCAPTCHA): verstecktes Feld, mindestens 3 Sekunden zwischen Laden und Absenden, höchstens 5 Anfragen pro Stunde je Anschluss. Auf „Mitmachen“ zusätzlich die Auswahl „Brandschutzerziehung für Kita oder Schule“ (C-05). | Muss |
| F-07 | Jugendfeuerwehr | Vorstellung, Gruppenstunde, Ansprechperson, Button „Schnuppern kommen“. Fotos nur mit Einwilligung der Eltern. | Muss |
| F-08 | Verein & Chronik | Vorstandschaft, Mitgliedschaft und Chronik ab Gründung. Das Festjahr 2027 bleibt nach dem Jubiläum in der Chronik (J-06). Verweis auf die Partnerfeuerwehren. Einleitung, Vorstandschaft und Chronik im Backend pflegbar (B-21). Die Vorstandschaft zeigt die Ämter laut Satzung § 8: Vorsitz, stellvertretender Vorsitz, Kommandant, stellvertretende Kommandanten, Schriftführung, Kasse; als Beisitz Jugendwart, zwei Vertretungen der Mannschaft und zwei Vertretungen der Löschmeister. Namen nur nach Freigabe durch die Gewählten, bis dahin [Name]. | Muss |
| F-09 | Partnerfeuerwehren | Eigene Seite. Je Wehr (Ergolding, Oberglaim) eine Karte mit Kurzbeschreibung und Button „Zur Website“. Reine Links mit neuem Tab und rel=noopener, nichts eingebettet. Die Adressen pflegen die Admins im System-Bereich. | Muss |
| F-10 | Bürgerinfos, Fördermitglied, Impressum/Datenschutz | Siehe 2.7, 2.8 und 3.1. | Muss |
| F-11 | Navigation | Kopf mit Logo und Menü, ohne Notruf-Button (Notruf 112 steht auf der Startseite, F-01, und in den Bürgerinfos, C-01). Das Menü ist flach (Lastenheft 1.61): die meistbesuchten Seiten stehen direkt im Kopf, nur „Über uns“ klappt auf – **Aktuelles · Einsätze · Termine · Bürgerinfos · Über uns** (Verein & Chronik, Fahrzeuge & Technik, Jugendfeuerwehr, Partnerfeuerwehren). Rechts steht der einzige rote Knopf **„Mitmachen“** (zur Seite „Mitmachen“ mit Aktiv mitmachen, Jugendfeuerwehr und Fördermitglied werden), daneben dezent **„Anmelden“** mit Personen-Symbol. Es gibt keinen Eintrag „Start“ – das Logo führt zur Startseite. Im Festjahr steht über dem Kopf ein roter Streifen „125 Jahre Feuerwehr Piflas – alle Feste im Jubiläumsjahr 2027 ›“ mit Link zur Seite „125 Jahre“, bis zum 31.12.2027. Unter 1.100 px Breite stehen nur das Logo und ☰ ganz rechts; das Menü zeigt oben den roten Knopf „Mitmachen“, darunter die Seiten als Liste, „Über uns“ mit eingerückten Unterseiten und ganz unten dezent „Anmelden für Mitglieder“. Angemeldete sehen statt „Mitmachen“ und „Anmelden“ den Kopf aus B-06. In der obersten Ebene stehen höchstens sechs Einträge; neue Seiten kommen unter „Über uns“ oder auf eine bestehende Seite. Keine eigene Seite für den Gemeinderat. | Muss |
| F-12 | Fußzeile | Adresse, E-Mail, Telefon (nicht ständig besetzt), Impressum, Datenschutz, Instagram, Facebook, Partnerfeuerwehren, „Anmelden für Mitglieder“, Bildnachweis. | Muss |
| F-13 | Archiv | Ausgewählte alte Einsatzberichte aus Joomla übernehmen, alte Adressen mit 301 weiterleiten. | Soll |
| F-14 | Suche | Volltextsuche. | Kann |
| F-15 | Fotos in Beitrag und Einsatzbericht (Foto-Bühne) | Beiträge und Einsatzberichte sehen aus wie ein Beitrag in sozialen Netzwerken – im eigenen Design der Website, ohne fremde Logos. Oben steht die **Foto-Bühne**: das Foto, darauf je Foto ein Fortschrittsbalken, das Logo mit „Feuerwehr Piflas · Datum“ und unten auf einem dunklen Verlauf die Kategorie (bei Einsatzberichten die Einsatzart) und der Titel. Am Handy steht die Bühne randlos im Hochformat 4:5, Wischen wechselt das Foto, bei mehreren Fotos steht „Wischen für weitere Fotos →“ darauf; am Rechner steht sie über die Inhaltsbreite im Format 16:9 mit den Pfeilen ‹ › links und rechts. Passt ein Foto gut zur Bühne, füllt es sie aus; passt es nicht (z. B. Hochformat am Rechner, Querformat am Handy, Plakate), wird es **ganz** gezeigt und der Rand mit einer unscharfen, abgedunkelten Fassung desselben Fotos gefüllt – nie stark beschnitten. Darunter der Text und die Kategorie als #Schlagwort; am Rechner rechts daneben „n Fotos“ als Vorschaubilder, am Handy darunter. Das gezeigte Foto ist rot umrandet, Antippen zeigt ein anderes auf der Bühne. **Antippen der Bühne öffnet die Slideshow** über die ganze Fläche: ganzes Foto, „2 / 4“, Bildbeschreibung, ‹ › und die Pfeiltasten, Wischen am Handy; ✕ und Esc schließen. Die Slideshow blättert **nie von selbst** weiter. Ohne Foto stehen Titel und Kategorie wie bisher ohne Bühne. Alles ist per Tastatur bedienbar, jedes Foto hat seine Bildbeschreibung als Alternativtext. | Muss |

### 2.2 DIVERA 24/7

| ID | Anforderung | Prio |
| --- | --- | --- |
| D-01 | Neue Alarme werden alle 15 Minuten abgerufen und als Entwurf „Ausstehender Review“ angelegt. | Muss |
| D-02 | Übernommen werden nur Datum, Uhrzeit (auf die Viertelstunde gerundet), Einsatzart, Ortsteil (bei überörtlichen Einsätzen die Gemeinde) und eigene Fahrzeuge. Nie Straßen, Hausnummern, Namen, Meldertexte, Kennzeichen oder Patientendaten. Statt medizinischer Details steht „Unterstützung Rettungsdienst“. | Muss |
| D-03 | Zuordnung DIVERA-Stichwort → öffentliche Einsatzart mit Symbol, im Backend pflegbar. | Muss |
| D-04 | Veröffentlichung frühestens 2 Stunden nach dem Alarm (einstellbar), auch nach der Freigabe. | Muss |
| D-05 | Alle nicht-privaten Termine werden alle 15 Minuten übernommen, ebenso Änderungen und Absagen. Nur Titel, Datum, Uhrzeit, Ort und Kategorie, keine Angaben zu Teilnehmenden, keine Notizen. | Muss |
| D-06 | Der Zugangsschlüssel liegt nur auf dem Server. | Muss |
| D-07 | Entfällt (Lastenheft 1.62): keine Einsatzzahlen und keine Jahresstatistik auf der Website. Größere Lagen mit vielen Einsätzen (z. B. Unwetter) stehen oft als ein gemeinsamer Bericht – eine Zahl würde dann nicht stimmen. | – |
| D-08 | Fällt DIVERA aus, läuft die Website normal weiter. Der Fehler erscheint mit Fehlercode in der Ampel (A-03, A-11) und kommt per Mail. Im Freigabe-Bereich erscheint ein Hinweis mit dem Knopf „Einsatz von Hand anlegen“ (D-09). | Muss |
| D-09 | Einsatz von Hand: Kommandant und Admins legen Einsätze ohne DIVERA an (z. B. bei einer Störung) – mit denselben datensparsamen Feldern (D-02): Stichwort, Einsatzart, Einsatzort (Ortsteil oder bei überörtlichen Einsätzen die Gemeinde; Vorschlagsliste im Backend pflegbar; Eingaben mit Ziffern oder Straßenbezeichnungen werden abgewiesen), Datum, Alarmzeit (automatisch auf 15 Minuten gerundet), Fahrzeuge aus der Fahrzeugliste (B-21), Kurzbericht, Fotos, Instagram-Häkchen und Pflicht-Bestätigung (W-04). Alarmzeiten in der Zukunft werden abgewiesen. Die 2-Stunden-Regel (D-04) gilt auch hier: Liegt der Alarm kürzer zurück, wird der Bericht automatisch später veröffentlicht (Status „Geplant“). Kommt der Einsatz später doch aus DIVERA, entsteht kein Doppel. | Muss |

### 2.3 Freigabe

| ID | Anforderung | Prio |
| --- | --- | --- |
| W-01 | Für jeden Einsatz-Entwurf und jeden eingereichten Beitrag oder jede eingereichte Änderung bekommt die Freigabegruppe eine Nachricht mit Link. Zur Gruppe gehören alle mit der Rolle Kommandant (Kommandant, stellvertretender Kommandant, ggf. Vorstand) und auf Wunsch die Admins. Der Link führt bei Einsatzberichten in den Bereich „Einsätze“ (B-37), sonst in die „Freigabe“. | Muss |
| W-02 | Freigabe am Handy: Beiträge und Änderungen der Redaktion im Bereich „Freigabe“, Einsatzberichte im Bereich „Einsätze“ unter „Zu prüfen“ (B-37) – jeweils mit Zähler der offenen Einträge. | Muss |
| W-03 | Vor der Freigabe lassen sich Kurztext und Fotos ergänzen (Regeln wie B-11). | Muss |
| W-04 | Ohne Pflicht-Häkchen keine Veröffentlichung, serverseitig geprüft. Bei Einsätzen lautet es „keine erkennbaren Personen, Kennzeichen, Adressen oder vertraulichen Details“. Bei Beiträgen lautet es „Bildrechte geklärt, Abgebildete informiert bzw. einverstanden (bei Kindern die Eltern)“. | Muss |
| W-05 | Warnhinweis bei technischer Hilfe: Gibt es Verletzte oder Tote, wird erst veröffentlicht, wenn Polizei und Angehörige informiert sind. | Muss |
| W-06 | Häkchen „Auch auf Instagram“, getrennt von der Veröffentlichung auf der Website. | Muss |
| W-07 | Einsätze lassen sich verwerfen, Beiträge und Änderungen „Zurück zur Überarbeitung“ schicken, jeweils mit optionalem Hinweis. Verworfenes und Zurückgegebenes bleibt 30 Tage in der Liste „Verworfen und zurückgegeben“ und lässt sich wiederherstellen. Die einreichende Person sieht Zurückgegebenes mit Hinweis unter „Inhalte“ und kann es überarbeiten und neu einreichen. | Muss |
| W-08 | Änderungen der Redaktion an Beiträgen erscheinen in der Freigabe als Vergleich mit der aktuellen Fassung: nur geänderte Felder, Wort für Wort hervorgehoben (Entferntes rot durchgestrichen, Neues grün unterstrichen), unveränderte Absätze zusammengefasst, Fotos vorher → nachher. Seiten ändern nur Kommandanten, Vorstand und Admins direkt (B-21). Jede Karte zeigt oben die Art (Neuer Einsatzbericht, Neuer Beitrag, Änderung · Beitrag) und wer eingereicht hat; oben auf der Seite steht ein Überblick, wie viel von welcher Art wartet. Freigabe mit „Übernehmen“ bzw. „Veröffentlichen“. | Muss |
| W-09 | E-Mail an die Kommandanten: Bei jeder neuen Einreichung (Einsatz-Entwurf, Beitrag, Änderung, neues Fahrzeug oder Gerät) bekommen alle mit der Rolle Kommandant eine kurze E-Mail mit Link zur Freigabe. Solange etwas offen ist, kommt täglich zu einer einstellbaren Uhrzeit (Standard 7:00 Uhr, im System-Bereich unter „E-Mails“ abschaltbar, B-28) eine Erinnerung. Die Mail nennt nur die Art der Einreichung und die einreichende Person – keine Inhalte, keine Fotos und keine Knöpfe zum Freigeben (Verschwiegenheit, L-02). Freigegeben wird nur auf der Website nach Anmeldung mit 2-Faktor-Code. Ist schon alles erledigt, sagt die Seite das. Versand über den SMTP-Zugang des Hostings, ohne Tracking-Pixel. | Muss |

### 2.4 Instagram

Voraussetzung: @feuerwehrpiflas ist ein professionelles Konto (Business). Eine Facebook-Seite ist nicht nötig.

| ID | Anforderung | Prio |
| --- | --- | --- |
| I-01 | Vorschau mit den neuesten 9 Beiträgen, die der Server abruft und zwischenspeichert. Kein Instagram-Einbetten, keine Cookies, keine Datenübertragung an Meta beim Seitenaufruf. | Muss |
| I-02 | Freigegebene Einsätze und Beiträge mit Häkchen werden als Bild- oder Karussell-Post veröffentlicht. Ohne Foto erzeugt die Website eine Grafik im Feuerwehr-Design. | Muss |
| I-03 | Die Bildunterschrift kommt aus einer Vorlage mit Text, „Link in Bio“ und festen Hashtags. 2027 kommt #125JahreFFPiflas dazu. | Muss |
| I-04 | Der Zugangsschlüssel (Token) erneuert sich automatisch. Bei Problemen meldet sich die Ampel mit dem Knopf „Neu verbinden“, zusätzlich kommt eine Mail. | Muss |
| I-05 | Facebook-Crosspost. | Kann |

### 2.5 Konten, Rollen & Beiträge

| ID | Anforderung | Prio |
| --- | --- | --- |
| B-01 | Konten nur per Einladung durch einen Admin oder Kommandanten (Vorname, Nachname, E-Mail, Rolle; Vor- und Nachname sind getrennte Felder, B-34). Der Benutzername ist die E-Mail-Adresse und wird automatisch angelegt; bestehende Konten behalten ihren Benutzernamen (dort geht Anmelden mit Benutzername oder E-Mail-Adresse). Der Einladungslink gilt 7 Tage und lässt sich beliebig oft öffnen, bis das Passwort festgelegt ist (B-39); das Passwort vergibt das Mitglied selbst. Keine Selbstregistrierung. Jedes Konto hat genau eine Rolle; beim Anmelden wird keine Rolle gewählt (Mehrfachrollen sind später möglich, aber nicht geplant). Fehlermeldungen beim Anmelden verraten nicht, ob es eine E-Mail-Adresse gibt. | Muss |
| B-02 | Benutzerverwaltung (Bereich „Mitglieder“, Admins und Kommandanten), am Handy zuerst gedacht und platzsparend (Lastenheft 1.71). Reihenfolge: Kopf mit „Rundmails“ und „+ Einladen“ → Kennzahlen als eine Zeile kleiner Chips (aktive Konten, im aktiven Feuerwehrdienst, offene Einladungen, ohne 2-Faktor) → „Zu tun“ → Suche nach Vorname, Nachname oder E-Mail → Konten nach Rollen → Eingeladen → Admins → Ausgetreten → Nachwuchs (B-36). „Zu tun“ fasst zusammen, statt jede Person einzeln aufzuführen: offene Einladungen in einer Zeile mit den Namen, dem Ablaufdatum und „Ansehen ↓“ (springt zu „Eingeladen“); Einladungen, die in höchstens 2 Tagen ablaufen oder abgelaufen sind, je in einer eigenen Zeile mit „Erneut senden“; fehlende Pflicht-2-Faktor-Anmeldung in einer Zeile mit allen Namen. Die Konten stehen nach Rollen gruppiert zum Auf- und Zuklappen: Kommandanten, Vorstand, Redaktion, Mitglieder, Admins, dazu Eingeladen und Ausgetreten; „Admins“ und „Ausgetreten“ sind anfangs zugeklappt und zeigen in der Kopfzeile die Anzahl und eine Kurzinfo; innerhalb jeder Gruppe nach Nachname sortiert, bei gleichem Nachnamen nach Vorname. Jedes Konto ist eine kompakte Zeile: Kürzel in der Farbe der Rolle, Name, E-Mail und „Einsatzdienst“; ein Hinweis erscheint nur, wenn etwas fehlt oder abweicht („2-Faktor fehlt“, „Rundmails abbestellt“, bei Eingeladenen „bis <Datum>“ und „Erneut senden“, bei Ausgetretenen „Wieder aktivieren“). „⋯“ am Konto klappt an der Stelle auf (kein Popup, N-15): „Name ändern“, „Rolle ▸“, „Rolle geändert am … von …“ und Hinweise (eigenes Konto, Admin-Konto). „Rolle ▸“ klappt direkt am Konto auf (kein Popup, N-15): neue Rolle (Mitglied, Redaktion, Vorstand, Kommandant) mit einem Satz, was sie darf, Häkchen „Aktiver Feuerwehrdienst“ (E-10), „Speichern“; dazu „Zurückziehen“ bzw. „Austritt: deaktivieren“ mit Nachfrage an der Stelle; eingeladene Konten zeigen „Erneut senden“, ausgetretene „Wieder aktivieren“. „Name ändern“ klappt am Konto zwei Felder Vorname und Nachname auf (B-34). Am Rechner stehen die Rollen als Spalten nebeneinander; ein Konto in eine andere Spalte ziehen ändert die Rolle nach einer Nachfrage an der Stelle. Die Rolle Admin vergibt oder entzieht ein Admin nur im WordPress-Backend; Admin-Konten und die eigene Rolle lassen sich im Mitgliederbereich nicht ändern. Jede Änderung gilt sofort, steht im Protokoll (B-07) und lässt sich rückgängig machen (B-17). Wer zum letzten zweiten Admin würde, kann nicht herabgestuft werden (A-08). Lernergebnisse und Beiträge bleiben erhalten. „+ Einladen“ führt durch drei Schritte: Person (Vorname, Nachname, E-Mail) → Rolle (jede Rolle als Karte mit dem, was sie darf, dazu „Aktiver Feuerwehrdienst“) → Prüfen und senden (B-01, B-26). | Muss |
| B-03 | Die Rechte sind laut Rollentabelle fest im eigenen Plugin hinterlegt. | Muss |
| B-04 | 2-Faktor-Anmeldung ist Pflicht für Admins und Kommandanten und für Vorstand und Redaktion empfohlen. Mitglieder brauchen sie nicht (nur Lesen und Lernen, E-01). | Muss |
| B-05 | „Passwort vergessen“ per Mail (B-39): Der Link gilt 24 Stunden und lässt sich beliebig oft öffnen, bis das neue Passwort steht; wer noch kein Passwort hat, bekommt seine Einladung erneut. Die Antwort ist immer gleich, egal ob es die Adresse gibt. Nach 5 Fehlversuchen (Passwort oder 2-Faktor-Code) ist die Anmeldung 15 Minuten gesperrt (Annahme, Werte im System-Bereich änderbar). | Muss |
| B-06 | Der Mitgliederbereich ist voll am Handy bedienbar. Die untere Leiste zeigt nur die Bereiche der eigenen Rolle, höchstens sechs; Redaktionsplan, Termine und Seiten liegen deshalb unter „Inhalte“ (B-38). Der Kopf sieht für Angemeldete aus wie auf der öffentlichen Seite (F-11), im Mitgliederbereich und auf allen öffentlichen Seiten gleich (B-23): von links das zweizeilige Logo, der eigene Name (Vorname und Nachname untereinander, darunter die Rolle), rechts das Menü der öffentlichen Seiten, das Handbuch-Symbol mit dem Wort „Handbuch“ und ganz rechts – an der Stelle, wo abgemeldet „Anmelden“ steht – der gleich gestaltete Knopf „Abmelden“ (Lastenheft 1.69). Unter 1.100 px Breite (Tablet, Handy) stehen nur das Logo links und ☰ ganz rechts; das aufgeklappte Menü zeigt oben „Abmelden“, darunter Handbuch, Name und Rolle, dann die Seiten – ab 360 px ohne Überlappung. | Muss |
| B-07 | Verlauf: Jeder Beitrag, Einsatzbericht, jedes Fahrzeug und Gerät und die Seite „Verein & Chronik“ hat einen Verlauf mit Zeit, Person, Aktion (erstellt, bearbeitet, ausgeblendet, gelöscht, wiederhergestellt, rückgängig gemacht), Freigabe durch, optionaler Notiz und geänderten Feldern. Jede frühere Fassung lässt sich wiederherstellen (Redaktion: als Änderung zur Freigabe). Sicher: Einträge werden nur angehängt, niemand kann sie ändern oder löschen; die Person kommt aus der Anmeldung, nicht aus dem Formular; der Verlauf ist nur im Mitgliederbereich sichtbar. Darstellung: neueste Änderung oben, aktuelle Fassung markiert; je Eintrag Aktion, Zeit, Person, Freigabe und Notiz, darunter „Was wurde geändert?“ mit demselben Vergleich wie in der Freigabe (W-08). Schutz vor Spam: Speichern ohne Änderung erzeugt keinen Eintrag; Änderungen derselben Person am selben Inhalt innerhalb von 10 Minuten werden zusammengefasst; Begrenzung nach N-05; höchstens 50 Fassungen je Inhalt, ältere Zwischenstände werden ausgedünnt (die erste Fassung bleibt). Für Autorinnen und Autoren sichtbar: In der Übersicht „Inhalte“ steht bei jedem Beitrag und Einsatzbericht „Zuletzt geändert am … von …“. Hat jemand anderes einen eigenen Beitrag geändert (auch durch Freigabe einer Änderung), zeigt die Liste das Schild „Von … geändert“ und oben den Hinweis „… deiner Beiträge wurden von anderen geändert“; im Beitrag steht oben „… hat deinen Beitrag am … geändert“ mit Sprung zu „Was wurde geändert?“. Schild und Hinweis verschwinden, sobald die Autorin bzw. der Autor den Beitrag geöffnet hat. Zusätzlich protokolliert die Website Anmeldungen und Rechteänderungen. | Muss |
| B-08 | Bei Austritt deaktiviert ein Admin oder Kommandant das Konto nach Nachfrage, statt es zu löschen. Anmelden geht dann nicht mehr (gleiche Meldung wie bei unbekannter Adresse), Beiträge und Verlauf bleiben, Lernergebnisse werden sofort gelöscht (E-11). Wieder aktivieren ist möglich. Das eigene Konto und der zweite Admin (A-08) lassen sich nicht deaktivieren. | Muss |
| B-09 | Ein Beitrag besteht aus Titel, Kategorie (Verein, Übung, Jugendfeuerwehr, Bürgertipp), Text, Fotos, optionaler Bildbeschreibung, dem Instagram-Häkchen und der Pflicht-Bestätigung (W-04), dazu „Erscheint am“ (Datum und Uhrzeit, B-29) und das Häkchen „Auf der Startseite hervorheben“ (B-30). Kommandant und Admins veröffentlichen direkt, die Redaktion reicht zur Freigabe ein. | Muss |
| B-10 | Nach dem Speichern oder Veröffentlichen bleibt man angemeldet in der bisherigen Ansicht (z. B. „Inhalte“, „Freigabe“). Eine Meldung bestätigt es und bietet „Beitrag ansehen“ bzw. „Bericht ansehen“ – in der Rolle Redaktion „Vorschau ansehen“ mit dem Hinweis „Vorschau – noch nicht öffentlich“, bis freigegeben ist – sowie „Rückgängig“ (B-17). Beide Knöpfe stehen 30 Sekunden lang auch oben in „Zuletzt“. | Muss |
| B-11 | Fotos (alle Rollen): mehrere aus Kamera oder Galerie, vor dem Absenden einzeln entfernbar. Das erste ist das Titelbild. Beim Hochladen werden sie auf max. 1600 px verkleinert, Standort- und Kameradaten werden auch im Original entfernt. Nur Bilddateien sind erlaubt. | Muss |
| B-12 | Entfällt (Lastenheft 1.55): keine eigene Seite „Fotos“ mehr. Fotos werden im jeweiligen Beitrag, Einsatzbericht oder Fahrzeug hinzugefügt, ersetzt und entfernt (B-11, B-19, B-21). | – |
| B-13 | Handbuch: Das PDF „Handbuch Mitgliederbereich“ ist nach dem Anmelden im Kopf jeder Seite verlinkt (Buch-Symbol) und zusätzlich im System-Bereich. Es ist öffentlich nicht verlinkt, im Theme hinterlegt und von den Admins austauschbar. Inhalt und Pflege: A-06. | Muss |
| B-14 | Bearbeiten im Editor (B-19): Beiträge (Titel, Kategorie, Text, Fotos, Titelbild, Bildbeschreibung) und Einsatzberichte (Stichwort, Einsatzart, Einsatzort, Datum, Uhrzeit, Fahrzeuge, Kurzbericht, Fotos), jeweils mit Pflicht-Bestätigung (W-04) und optionaler Notiz für den Verlauf. Die Redaktion bearbeitet alle Beiträge, auch die anderer, aber keine Einsatzberichte; ihre Änderung geht zur Freigabe, bis dahin bleibt die bisherige Fassung online. Kommandant und Admins bearbeiten zusätzlich alle Einsatzberichte, jeweils sofort online. Änderungen werden nicht erneut auf Instagram gepostet. | Muss |
| B-15 | Ausblenden: Mit denselben Rechten wie bei B-14, aber ohne Freigabe, lässt sich ein Beitrag oder Einsatz sofort von der Website nehmen. Er bleibt gespeichert und lässt sich wieder einblenden. Ausgeblendetes erscheint nirgends öffentlich, auch nicht in der Einsatzstatistik. Ein Instagram-Post bleibt bestehen; darauf weist die Website hin. | Muss |
| B-16 | Löschen: Kommandanten und Admins, für alle Inhalte (Beiträge, Einsatzberichte, Lernthemen, Fahrzeuge und Geräte), immer erst nach einer Nachfrage. Gelöschtes kommt immer in den Papierkorb, lässt sich 30 Tage lang wiederherstellen und wird danach endgültig gelöscht; bei Lernthemen verschwinden die Ergebnisse erst mit dem endgültigen Löschen. Gelöschte oder ausgeblendete Einsätze legt der DIVERA-Abgleich nicht erneut an. Ausnahme: Fahrzeuge und Geräte können auch Kommandanten entfernen und wiederherstellen (B-21). | Muss |
| B-17 | Rückgängig: Nach jeder Änderung (speichern, ausblenden, löschen, entfernen, freigeben, verwerfen, zurückgeben, Einstellungen, Fotos, Einladungen, Notbetrieb) zeigt die Meldung einige Sekunden lang den Knopf „Rückgängig“, der den Stand davor wiederherstellt. Zusätzlich bleibt die letzte Aktion 30 Sekunden lang oben auf jeder Seite des Mitgliederbereichs und – für Angemeldete – auch auf der öffentlichen Seite sichtbar („Zuletzt: … · Rückgängig“), damit z. B. ein gerade veröffentlichter Beitrag oder Einsatzbericht direkt auf seiner Seite zurückgenommen werden kann. Das gilt für alle Eingaben, auch Veröffentlichen, Einplanen und Einladen. Danach helfen Verlauf (B-07), Papierkorb (B-16) und die Liste „Verworfen und zurückgegeben“ (W-07). Das Rückgängigmachen steht selbst im Verlauf. Ein Instagram-Post bleibt bestehen; darauf weist die Website hin. Ausnahme: Testversuche im Bereich „Lernen“ lassen sich nicht rückgängig machen (E-07). | Muss |
| B-18 | Übersicht „Inhalte“ als Arbeitsliste, am Handy zuerst gedacht und ausgelegt auf mehrere hundert Einträge: oben die Suche (beim Tippen: Titel, Text, Ort, Fahrzeug, Name), darunter Status-Reiter mit Anzahl – Alle, Entwürfe, Wartet, Geplant, Online, Zurück, Ausgeblendet – und die Art als Chips (Alle, Berichte, Übungen). Jahr sowie Beispiele und Platzhalter stehen unter „Weitere Filter“ zum Aufklappen; alles ist kombinierbar, mit Trefferzahl und „Filter zurücksetzen“. Ganz oben „Für dich“: zurückgegebene und von anderen geänderte eigene Beiträge. Jede Zeile zeigt Titelbild (sonst „Foto folgt“), Titel, den Status als Farbe (Entwurf grau, Wartet gelb, Geplant blau mit Termin, Online grün, Ausgeblendet dunkel, Zurück rot), Kategorie, Person, Datum, „Startseite bis …“ (B-30) und „Zuletzt geändert am … von …“ (B-07). „⋯“ klappt direkt unter der Zeile die passenden Aktionen auf – kein Popup (N-15): Bearbeiten, Ansehen bzw. Vorschau, Sofort veröffentlichen (bei geplanten Beiträgen, nur wer direkt veröffentlicht), Termin ändern, Zurück in den Entwurf, Verlauf, Ausblenden bzw. Einblenden, Löschen mit Nachfrage an der Stelle. „+ Beitrag“ steht am Handy immer unten rechts über der Leiste. Die neuesten 20 zuerst, weitere mit „Weitere 20 anzeigen“. Am Rechner (ab 1100 px Breite) stehen Liste und Editor nebeneinander; mit der Mehrfachauswahl lassen sich mehrere Beiträge auf einmal ausblenden, in den Entwurf zurücknehmen und (Kommandant, Admin) löschen – mit einem „Rückgängig“ für alle. Kommandanten und Admins sehen unten zusätzlich den Papierkorb. Einsatzberichte stehen im eigenen Bereich „Einsätze“ mit derselben Arbeitsliste (B-37). | Muss |
| B-19 | Editor: Ein Eintrag öffnet sich auf einer eigenen Seite (am Rechner rechts neben der Liste, B-18). Oben „← Zur Übersicht“ und „Auf diesem Gerät gesichert hh:mm“: Eingaben werden laufend im Browser gesichert; nach Abbruch, leerem Akku oder Neuladen bietet der Editor sie mit „Übernehmen“ oder „Verwerfen“ wieder an. Beiträge sind in Abschnitte zum Auf- und Zuklappen gegliedert: Inhalt (Titel, Kategorie, Text), Fotos (mit Anzahl), Veröffentlichung (B-29, B-30). Speichern bzw. Einreichen, „Entwurf speichern“, „Vorschau“ (auch für Unveröffentlichtes) und „Abbrechen“ stehen in einer Leiste, die unten immer sichtbar bleibt. Darunter „Weitere Aktionen“ und der Verlauf (B-07); „Termin ändern“ und „Verlauf“ aus der Liste springen direkt an die Stelle. Fotos: hinzufügen, einzeln entfernen und per „Titelbild“ nach vorn holen, ohne dass Eingaben verloren gehen; gilt auch für Einsätze in der Freigabe (W-03). Zurück zur Übersicht mit „← Zur Übersicht“ oder der Zurück-Taste. | Muss |
| B-20 | Grenzen gegen Missbrauch: Höchstlängen für alle Textfelder ohne Ausnahme (z. B. Titel 120, Text 8.000 Zeichen), Fotos laut B-11. Ein doppelt abgeschicktes Formular (Doppeltipp, langsames Netz) erzeugt nichts doppelt. | Muss |
| B-21 | Seiten pflegen (in „Inhalte“ unter „Seiten“, B-38; nur Kommandanten, Vorstand und Admins, Änderungen sofort online): Verein (Einleitung, Vorstandschaft als Zeilen Amt – Name), Chronik (Jahr, Titel, Text; automatisch nach Jahr sortiert), Fahrzeuge (Name, Kurzname für Einsatzberichte, Beschreibung, Foto, Bildbeschreibung, Hervorhebung „Neu im Fuhrpark“ mit Vorstellungstext) und Ausrüstung (Bezeichnung, Foto, Bildbeschreibung; zurzeit deaktiviert: nicht auf der Website und nicht im Menü, die Daten bleiben erhalten). Neue Fahrzeuge und Geräte legen Kommandanten, Vorstand und Admins an; entfernen dürfen Kommandanten und Admins (Nachfrage, 30 Tage wiederherstellbar). Die Redaktion und Mitglieder sehen „Seiten“ nicht. Neue Fahrzeuge stehen sofort im Formular „Neuer Einsatz“ zur Auswahl. | Muss |
| B-22 | Zähler an den Bereichen: Ist etwas zu tun, zeigt das Symbol in der unteren Leiste eine rote Zahl – Freigabe: offene Einreichungen der Redaktion; Einsätze: Einsatzberichte zu prüfen; Inhalte (Redaktion): „Zurück an dich“; Lernen: das Thema des Monats ist noch nicht bestanden, für Kommandanten zusätzlich je fehlendem Thema für diesen oder nächsten Monat; System: Hinweise der Schnittstellen. Ist alles erledigt, verschwindet die Zahl. Vorlesesoftware liest die Zahl mit Klartext vor (z. B. „Freigabe, 4 warten auf Freigabe“). | Muss |
| B-23 | Angemeldet bleiben auf der öffentlichen Seite: Wer angemeldet ist, sieht auch auf den öffentlichen Seiten den Kopf aus B-06 (Logo, Name und Rolle, Menü, „Abmelden“, Handbuch) und die untere Leiste mit den eigenen Bereichen und Zählern (B-22), über die es zurück in den Mitgliederbereich geht. In der Fußzeile steht statt „Anmelden für Mitglieder“ „Zum Mitgliederbereich“. Niemand fällt beim Ansehen eines Beitrags aus dem Mitgliederbereich heraus. | Muss |
| B-24 | Testphase und offizieller Start: Leere Bereiche werden mit Platzhaltern gefüllt (Lorem ipsum und ein Platzhalter-Foto, je Rubrik mindestens drei Beiträge, Fotos bei Fahrzeugen und Ausrüstung), die die Redaktion im Mitgliederbereich bearbeitet. Beispiele und Platzhalter sind gekennzeichnet („wird vor dem Start gelöscht“). Die Redaktion markiert bei jedem Beispiel oder Platzhalter „Beim offiziellen Start behalten“ – erst möglich, wenn kein Lorem ipsum und kein Platzhalter-Foto mehr enthalten ist. Vor dem Start löscht ein Admin im System-Bereich alle übrigen Beispiele und Platzhalter mit einem Klick (nach Nachfrage, mit Anzeige, was gelöscht wird und was bleibt); markierte Einträge bleiben als normale Inhalte. Die Prüfliste warnt, solange Beispiele, Platzhalter oder „Lorem ipsum“ vorhanden sind. Gelöscht wird ausschließlich, was als Beispiel oder Platzhalter markiert ist: Alles, was im Mitgliederbereich angelegt wird (Beiträge, Einsatzberichte, Termine, Lernthemen, Fotos, Seiten), bleibt erhalten – ein eigener Test prüft das vor jeder Auslieferung. | Muss |
| B-25 | Sicherung vor dem Löschen: Das Löschen nach B-24 geht erst, wenn (1) ein Admin in den letzten 24 Stunden im System-Bereich „Inhalte sichern“ heruntergeladen hat (WordPress-Export aller Beiträge, Einsatzberichte, Termine, Seiten, Lernthemen und Fotos) und (2) mit einem Häkchen bestätigt, dass ein vollständiges Backup von heute (Datenbank und Fotos) vorliegt. Beides prüft der Server, nicht nur die Oberfläche. Zeitpunkt der Sicherung, Person und Ergebnis des Löschens werden festgehalten. | Muss |
| B-26 | Einladungsmail im Design der Website (B-01): Absender „Feuerwehr Piflas“ mit der Adresse noreply@ der eigenen Domain (nicht „WordPress“ oder wordpress@), rotes Kopfband mit dem zweizeiligen Logo – groß, links, ohne Zusatz „Mitgliederbereich“ (Lastenheft 1.65) – und der Balken-Grafik als hellem Wasserzeichen rechts unten bis an den unteren Rand (wie im 112-Feld), unten gerade abgeschlossen, „Servus [Vorname]!“ und „Du bist zum Mitgliederbereich der Website der Feuerwehr Piflas eingeladen.“, großer Knopf „Anmelden“ über die volle Breite als zentrales Element, im Standard-Design mit Balken-Grafik (N-08, N-14; der Link führt zum Festlegen des Passworts), darunter „Der Link gilt 7 Tage, bis [Datum].“ und der Textlink „Hier tippen: Passwort festlegen und Anmelden“ (Lastenheft 1.68 – manche Mail-Programme zeigen den Knopf als Bild erst nach Freigabe; ), dann die Box „So geht’s beim ersten Mal“ mit nummerierten Schritten je Rolle – ohne 2-Faktor-Pflicht: auf „Anmelden“ tippen, Passwort zweimal eingeben (Regeln aus B-39), Fertig (später auf der Website oben über „Anmelden“ mit E-Mail-Adresse und Passwort), bei Redaktion und Vorstand mit dem Hinweis, dass die 2-Faktor-Anmeldung empfohlen ist; Kommandant und Admin: App aufs Handy laden (Google oder Microsoft Authenticator, iPhone: „Passwörter“), Anmelden und Passwort, 2-Faktor einrichten (am Rechner scannen, nur am Handy QR-Code antippen oder „Schlüssel kopieren“), Fertig –, Hinweis auf das Handbuch ohne Link (Lastenheft 1.69: die Einladung enthält nur Links zur Erstanmeldung, auch keine Web-Adresse im Text, die Mail-Programme selbst verlinken) und Name der einladenden Person für Fragen. HTML mit Textfassung; Das Kopfband ist ein eingebettetes Bild, der Knopf ist Text (HTML, rot) – nichts wird nachgeladen, kein Tracking (Lastenheft 1.70). Betreff „Einladung von [Name] zum Mitgliederbereich der Feuerwehr Piflas“, Antworten gehen an die einladende Person. Ohne Bilder bleibt der Knopf als Textlink nutzbar. Adresse und Name kommen automatisch aus der Website. Gilt auch für „Erneut senden“ (Betreff mit „Erinnerung:“). | Muss |
| B-27 | Einheitliche E-Mails: Alle Mails der Website – Einladung (B-26), Lernen: neues Thema, Erinnerung und letzte Erinnerung (E-33), Freigabe: neue Einreichung und tägliche Erinnerung (W-09), Test-Mail und Mitmach-Anfrage (F-06) – haben dasselbe Design: Absender „Feuerwehr Piflas“, Kopfband mit Logo und Wasserzeichen, „Servus [Vorname]!“, Einleitung, bei Bedarf Karten (z. B. offene Lernthemen, jede mit Link direkt zum Inhalt), Liste oder Angaben, großer Knopf im Standard-Design („Anmelden“, „Jetzt lernen“, „Zur Freigabe“, „Zum Mitgliederbereich“), Hinweis und Fußzeile mit dem Grund der Mail. HTML mit Textfassung, Bilder eingebettet, kein Tracking. | Muss |
| B-28 | E-Mails verwalten (Admins, Bereich „System“ → „E-Mails“): jede Mail-Art mit Empfängern und Betreff; „Vorschau“ zeigt die Mail mit Beispieldaten, „Test-Mail an mich“ verschickt sie an die eigene Adresse, „Texte bearbeiten“ ändert Betreff, Einleitung und Hinweis (Platzhalter wie {vorname}, {titel}, Längengrenzen), „Standardtexte“ stellt den Ausgangstext wieder her. Anrede, Karten, Knopf und Fußzeile setzt die Website. Dazu die tägliche Erinnerung an offene Freigaben: an/aus und Uhrzeit (W-09). | Muss |
| B-29 | Geplant veröffentlichen und gemeinsam vorbereiten: Jeder Beitrag hat „Erscheint am“ mit zwei Möglichkeiten: „Sofort veröffentlichen“ (Standard) – er erscheint direkt nach der Freigabe bzw. beim Veröffentlichen – oder „Zu einem Termin“ mit Datum und Uhrzeit (Datum vorbelegt mit dem jeweils heutigen Tag). Liegt der Termin in der Zukunft, erscheint der Beitrag automatisch zu diesem Zeitpunkt (Status „Geplant · erscheint am …“); bis dahin ist er nicht öffentlich. Ein Termin in der Vergangenheit gilt als „sofort“, höchstens ein Jahr im Voraus. „Entwurf speichern“ legt einen Beitrag ab, ohne ihn einzureichen: Alle in der Redaktion sowie Kommandanten und Admins sehen und bearbeiten ihn unter „Inhalte“ (Status „Entwurf“), so lässt sich z. B. der Beitrag zum Dorffest gemeinsam vorbereiten; für einen Entwurf genügen der Titel und kein Termin, die Pflicht-Bestätigung (W-04) erst beim Einreichen bzw. Veröffentlichen. „Zurück in den Entwurf“ (unter „Weitere Aktionen“, für alle, die den Beitrag bearbeiten dürfen) nimmt einen geplanten oder eingereichten Beitrag zurück: Er ist wieder ein Entwurf ohne Termin, erscheint nicht und steht nicht mehr in der Freigabe; die Hervorhebung bleibt eingestellt. Wartet noch eine Änderung auf Freigabe, wird erst diese erledigt. Die Freigabe zeigt den Termin und die Hervorhebung (B-30). Geplante Beiträge lassen sich bis zum Termin bearbeiten, verschieben, mit „Sofort veröffentlichen“ vorziehen oder ausblenden (Änderungen der Redaktion über die Freigabe, W-08). Ist ein Beitrag online, steht statt des Termins „Online seit …“. Bei einem geplanten Beitrag nennt der Hinweis unter dem Formular den Termin („Geplant: erscheint am … – deine Änderungen erscheinen mit dem Beitrag“), nie „sofort online“. | Muss |
| B-30 | Hervorhebung auf der Startseite: Mit dem Häkchen „Auf der Startseite hervorheben“ und „bis“ (Datum, Standard 14 Tage nach dem Erscheinen, höchstens 60 Tage) erscheint der Beitrag ab seinem Termin als Banner über die volle Breite direkt über „Termine und Einsätze“ (F-01): Titelbild abgedunkelt, Kategorie, Titel, Anfang des Textes und der Balken-Knopf „Zum Beitrag“ (N-14); ohne Foto auf dunklem Grund. Es gibt nur einen Platz: Sind mehrere Beiträge hervorgehoben, steht der zuletzt erschienene dort. Nach dem „bis“-Datum, beim Ausblenden oder Löschen verschwindet das Banner automatisch; ohne hervorgehobenen Beitrag entfällt der Bereich. In „Inhalte“ ist ein hervorgehobener Beitrag mit „Startseite bis …“ gekennzeichnet. | Muss |
| B-31 | Rundmails (Vorstand, Kommandanten, Admins): eigene E-Mails im Design der Website (B-27) schreiben und an eine Empfängerliste schicken – z. B. die Einladung zur Monatsübung oder eine Info mit Anhang. Alle erreichen sie im Bereich „Mitglieder“ über „Rundmails“ (Lastenheft 1.63; der Vorstand sieht dort nur „Nachwuchs“ und „Rundmails“, B-36). Die Übersicht zeigt „Geplant“ (Termin, bei wiederkehrenden „jeden Monat am …“, Anzahl Empfänger), „Entwürfe“ (wer zuletzt geändert hat), „Verschickt“ (Zeit, Anzahl Empfänger, Anhänge – keine Namen) und „Vorlagen“ sowie den Knopf „+ Rundmail“. Schreiben in zwei Schritten (am Rechner links, die Vorschau der echten Mail rechts daneben): (1) Betreff (bis 120 Zeichen) und Text (bis 8.000 Zeichen) mit einfacher Formatierung über die übliche Werkzeugleiste direkt am Textfeld (wie in jedem Mail-Programm: Fett, Kursiv, Aufzählung, Link, „{ } Vorname“) und Platzhaltern {vorname} und {name}; bis zu 5 Anhänge (PDF, JPG, PNG, zusammen höchstens 10 MB); optional ein Knopf mit Beschriftung und Link (Standard „Zum Mitgliederbereich“). Die Website setzt Kopfband, Anrede-Design und Fußzeile („Diese Rundmail kommt von [Name] für die Feuerwehr Piflas e.V.“) – die Mail sieht immer aus wie die Website. (2) Empfänger und Versand (B-32). Der Entwurf wird automatisch gesichert („gesichert 10:14“); alle Berechtigten sehen und bearbeiten Entwürfe und geplante Rundmails gemeinsam. Eine Rundmail lässt sich als Vorlage speichern; mitgeliefert sind „Monatseinladung“, „Kurze Info“ und „Einladung mit Anmeldung“. „Vorschau“ zeigt die Mail für eine Beispielperson, „Test an mich“ schickt sie an die eigene Adresse. | Muss |
| B-32 | Empfänger und Versand der Rundmail: „An wen?“ – „Alle Benutzer“ (Standard), „Aktiver Feuerwehrdienst“ oder einzelne Rollen (Mehrfachauswahl), jeweils mit Anzahl; nur aktive Konten, keine offenen Einladungen und keine Ausgetretenen. Dazu „Zusätzliche Adressen“ (eine pro Zeile, höchstens 50, Prüfung des Formats, doppelte werden zusammengefasst) – nur von Menschen, die einverstanden sind (L-18). „Wann?“ – „Sofort senden“, „Zu einem Termin“ (Datum und Uhrzeit, höchstens ein Jahr im Voraus) oder „Jeden Monat“ (Tag 1–28 und Uhrzeit, optional „bis“). Der Hauptknopf nennt die Zahl („An 54 senden“ bzw. „An 54 planen“); vor dem Senden fragt die Website an der Stelle nach (N-15), erst „Ja, jetzt senden“ verschickt. Die Empfängerliste wird erst beim Versand ermittelt – wer bis dahin neu dazukommt oder austritt, ist berücksichtigt. Jede Person bekommt eine eigene Mail (niemand sieht die anderen Empfänger), Anrede mit Vorname; zusätzliche Adressen bekommen „Servus!“. Jede Mail hat unten den Link „Keine Rundmails mehr“: ein Klick ohne Anmeldung trägt die Adresse aus; Bei Benutzern steht in der Benutzerverwaltung „Rundmails abbestellt“; auf Wunsch der Person trägt ein Kommandant oder Admin sie dort wieder ein („Rundmails wieder zulassen“). Einladungen, Lern- und Freigabe-Mails sind davon nicht betroffen. Geplante Rundmails lassen sich bis zum Termin bearbeiten, verschieben, „Jetzt senden“ oder „Zurück in den Entwurf“ nehmen; bei wiederkehrenden geht das für den nächsten Termin, „Wiederholung beenden“ stoppt sie. | Muss |
| B-33 | Rundmail technisch: Versand über den Mail-Versand des Hosters (Kapitel 4.1) in Paketen von höchstens 20 Mails pro Minute per Zeitsteuerung, damit der Anbieter nicht sperrt; doppeltes Absenden ist ausgeschlossen (eine Rundmail wird nur einmal je Termin verschickt). Nicht zustellbare Adressen werden gezählt („52 von 54 zugestellt, 2 Fehler“) und im Verlauf mit Grund vermerkt, für Benutzer nur dem Admin sichtbar. Anhänge liegen geschützt (nicht öffentlich abrufbar) und werden mit der Rundmail gelöscht. Verschickte Rundmails bleiben 12 Monate in „Verschickt“ (Text, Anhänge, Anzahl – Empfängerliste nur als Zahl) und werden dann automatisch gelöscht. Grenzen: höchstens 5 Rundmails pro Tag, höchstens 100 Empfänger je Rundmail; die Zeitsteuerung läuft auch, wenn niemand die Website aufruft (Cron des Servers). | Muss |
| B-34 | Vorname und Nachname: Jedes Konto hat Vorname und Nachname als getrennte Pflichtfelder (je bis 40 Zeichen), beim Einladen nebeneinander, am Handy untereinander. Angezeigt wird überall „Vorname Nachname“ (Konten, Verlauf, Autorin bzw. Autor, Freigabe); Listen von Personen sind nach Nachname sortiert. Die Anrede in allen Mails (B-27, Rundmail B-32) nutzt den Vornamen („Servus Anna!“), der Platzhalter {name} den ganzen Namen. Kommandanten und Admins ändern den Namen am Konto über „Name ändern“ (Inline, kein Popup, N-15), z. B. bei einem Tippfehler oder nach einer Heirat; die Änderung gilt sofort, steht im Protokoll (B-07) und lässt sich rückgängig machen (B-17). Admin-Konten ändert nur ein Admin. Bestehende Konten mit nur einem Namensfeld werden beim Update einmalig aufgeteilt: das letzte Wort wird der Nachname, alles davor der Vorname; Unpassendes korrigiert man über „Name ändern“. | Muss |
| B-35 | Termine pflegen (Kommandanten, Vorstand, Admins), am Handy zuerst gedacht: Alle erreichen die Termine im Bereich „Inhalte“ über „Termine“ (B-38). Die Liste zeigt die kommenden Termine nach Datum – Datum als Kalenderblatt, Titel, Uhrzeit und Ort, Kategorie, „Nur intern“ –, umschaltbar auf „Vergangen“ (letzte 12 Monate, neueste zuerst). „⋯“ klappt an der Zeile „Bearbeiten“ und „Löschen“ auf (kein Popup, N-15); Löschen fragt an der Stelle nach. „+ Termin“ (am Handy unten rechts) und „Bearbeiten“ öffnen das Formular: Titel (Pflicht, bis 120 Zeichen), Datum (Pflicht, höchstens zwei Jahre im Voraus), Uhrzeit (optional), Ort (bis 60 Zeichen), Kategorie (Übung, Jugend, Verein, Jubiläum, Intern) und das Häkchen „Nur intern – erscheint nicht auf der Website“. Änderungen sind sofort auf der Website (F-04), werden protokolliert (B-07) und lassen sich rückgängig machen (B-17). Gelöschte Termine stehen 30 Tage unter „Gelöscht“ und lassen sich wiederherstellen (B-16). Termine aus DIVERA (D-05) tragen „aus DIVERA“ und sind hier nur lesbar – geändert werden sie in DIVERA, sonst überschreibt sie der nächste Abgleich. Doppelt abgeschickt entsteht kein zweiter Termin (B-20). | Muss |
| B-36 | Nachwuchs (Admins, Kommandanten, Vorstand) im Bereich „Mitglieder“ ganz unten, weil er seltener gebraucht wird (Lastenheft 1.71): zugeklappt eine Zeile „Nachwuchs über die Website“ mit Kurzfassung (Anzahl im aktuellen Jahr je Interesse), aufgeklappt wie viele Leute über die Website mitmachen wollen. Beim Vorstand, der im Bereich nur den Nachwuchs sieht, ist er aufgeklappt. Zeitraum als Chips „<aktuelles Jahr>“, „Letzte 12 Monate“ und „Seit Start“. Oben die Gesamtzahl („44 Leute wollen 2026 mitmachen“, dazu das Vorjahr bzw. die 12 Monate davor, sobald es dafür Zahlen gibt), darunter je eine Kachel mit Farbe für Aktiv im Einsatzdienst, Jugendfeuerwehr, Fördermitglied und Erst mal reinschnuppern (Zahl und Veränderung zum Vorjahr), ein Balkendiagramm „Anfragen je Monat“, gestapelt nach Interesse (bei „Seit Start“ je Jahr), mit Legende, und darunter „Woher“ (Startseite oder Seite „Mitmachen“) sowie die Anfragen zur Brandschutzerziehung, die nicht als Nachwuchs zählen. Grundlage ist ein Zähler: Für jede gültige Anfrage aus dem Formular „In 30 Sekunden melden“ (F-06) zählt die Website Monat, Interesse und Formular um eins hoch – ohne Name, Kontakt, IP-Adresse oder Cookies; Spam (verstecktes Feld, zu schnell, zu viele) zählt nicht. Gezählt wird ab der Einführung, frühere Anfragen gibt es nicht. Der Vorstand sieht im Bereich „Mitglieder“ nur „Nachwuchs“ und den Knopf „Rundmails“, keine Konten und kein „Einladen“. | Muss |
| B-37 | Bereich „Einsätze“ (Kommandanten und Admins, Lastenheft 1.64): Einsatzberichte erstellen, verwalten und freigeben an einer Stelle. Oben „Einsätze“ mit dem roten Knopf „+ Einsatz“ (von Hand anlegen). Darunter „Zu prüfen“ mit Anzahl: automatisch aus DIVERA erzeugte und von Hand angelegte Einsatzberichte, die noch nicht online sind. Jeder Bericht zeigt die übernommenen Angaben (Einsatzart, Zeit, Ortsteil, Fahrzeuge) und lässt Kurzbericht, Fotos und „Auch auf Instagram posten“ ergänzen; nach dem Häkchen „Geprüft“ „Veröffentlichen“ oder „Verwerfen“ (30 Tage wiederherstellbar unter „Verworfen“). Darunter die Arbeitsliste aller Einsatzberichte wie in „Inhalte“ (B-18): Suche, Status-Reiter mit Anzahl, Jahr, „⋯“ mit Bearbeiten, Ansehen, Verlauf, Ausblenden und Löschen, unten der Papierkorb. Am Rechner (ab 1.100 px) stehen links die Liste mit den zu prüfenden Berichten oben und rechts der gewählte Bericht zum Prüfen oder Bearbeiten; am Handy stehen die zu prüfenden Berichte als Karten oben. Die rote Zahl an „Einsätze“ zeigt die zu prüfenden Berichte (B-22); Mails zu neuen Einsatzberichten verlinken hierher (W-01). Der Hinweis auf eine DIVERA-Störung steht hier. Die Freigabe enthält nur noch Beiträge und Änderungen der Redaktion. | Muss |
| B-38 | „Inhalte“ bündelt alles, was auf der Website steht (Lastenheft 1.64): oben ein Umschalter „Beiträge · Termine · Seiten“ – jeweils nur, wofür die eigene Rolle berechtigt ist (Redaktion: Beiträge, ohne Umschalter; Vorstand: Termine und Seiten; Kommandanten und Admins: alle drei). Darunter die jeweilige Liste bzw. Pflege (B-18, B-35, B-21). Einen eigenen Bereich „Seiten“ oder „Termine“ gibt es nicht mehr; der Vorstand hat statt dessen den Bereich „Inhalte“. | Muss |
| B-39 | Ersteinrichtung und Passwort – verlässlich auch ohne IT-Erfahrung (Lastenheft 1.68). Grundsatz: Jeder Weg führt zum Ziel, auch wenn jemand Schritte doppelt, in anderer Reihenfolge, zu spät oder auf einem anderen Gerät macht; keine Sackgasse, keine Schleife. (1) Einladungslink: gilt 7 Tage und lässt sich beliebig oft öffnen, bis das Passwort festgelegt ist – auch in einem anderen Browser oder auf einem anderen Gerät; jedes Öffnen führt direkt zu „Passwort festlegen“. „Erneut senden“ schickt denselben Link (ältere Mails bleiben gültig) und verlängert ihn auf 7 Tage. (2) Passwort festlegen: leeres Feld ohne vorgeschlagenes Zufallspasswort, zur Bestätigung zweimal eingeben („Passwort wiederholen“); beide Felder zeigen die Eingabe wie üblich als Punkte, „Passwort anzeigen“ blendet beide zugleich ein und aus, und am Handy schalten beide weder Großschreibung noch Autokorrektur ein (sonst entstehen ungewollt zwei verschiedene Passwörter) (Lastenheft 1.71); mindestens 8 Zeichen mit Groß- und Kleinbuchstaben und einem Sonderzeichen – die Anforderungen werden beim Tippen abgehakt und gelten auch beim Ändern im Profil –, keine Hürde „schwaches Passwort bestätigen“, klare Fehlermeldungen (nicht die neutrale Anmelde-Meldung), kurze Erklärung. Nach dem Speichern ist die eingeladene Person sofort angemeldet und landet im Mitgliederbereich (Admins und Kommandanten zuerst bei der 2-Faktor-Einrichtung, B-04). (3) Link nach dem Festlegen erneut geöffnet: Anmeldeseite mit „Du hast dein Passwort schon festgelegt – melde dich an“. (4) Link abgelaufen oder ungültig: Seite „Passwort vergessen“ mit klarem Hinweis; E-Mail-Adresse eingeben und sofort einen neuen Link bekommen – ohne Admin. (5) „Passwort vergessen“: Wer noch kein Passwort hat, bekommt seine Einladung noch einmal (derselbe Link, wieder 7 Tage gültig); alle anderen eine Mail im Design der Website (B-27) mit Link, 24 Stunden gültig und beliebig oft nutzbar, bis das neue Passwort steht. Mehrfach angefordert kommt derselbe Link – eine neue Mail macht die vorige nicht ungültig. Höchstens 3 Mails pro Stunde je Konto. Nach dem Speichern: Anmeldeseite mit „Dein neues Passwort ist gespeichert – melde dich jetzt an“. (6) Die Anmeldeseite erklärt, ohne zu verraten, ob es ein Konto gibt: „Neu eingeladen? Öffne den Link aus deiner Einladungsmail … Link abgelaufen oder Mail weg? Tippe auf „Passwort vergessen?““; nach dem Absenden: „Schau in dein Postfach – auch in den Spam-Ordner; die Mail kommt von „Feuerwehr Piflas““. (7) Admins bekommen keine Mail, wenn jemand sein Passwort festlegt. Absender aller Mails ist „Feuerwehr Piflas“ mit der Adresse noreply@ der eigenen Domain, nie „WordPress“ oder wordpress@. (8) 2-Faktor-Einrichtung (Kommandanten, Admins): nach dem Passwort direkt angesprungen, auf Deutsch, mit Anleitung auch für „nur ein Handy“ – QR-Code antippen öffnet die App, Knopf „Schlüssel kopieren“ für den Einrichtungsschlüssel; App-Beispiele Google und Microsoft Authenticator, auf dem iPhone die App „Passwörter“ von Apple. | Muss |
| B-40 | Konto endgültig löschen (Lastenheft 1.68, nur Admins, im WordPress-Backend unter „Mitglieder“): für Test-Konten oder Adressen, die es nicht mehr gibt. „Endgültig löschen“ an jedem Konto außer dem eigenen; Nachfrage direkt an der Stelle (N-15) mit dem Hinweis, dass es nicht rückgängig zu machen ist und dass für einen Austritt „Austritt: deaktivieren“ (B-08) gedacht ist. Beiträge und Einsatzberichte des Kontos bleiben erhalten und gehören danach der löschenden Person; Lernergebnisse und Einstellungen des Kontos werden gelöscht. Admins nur, solange danach mindestens zwei aktive Admins bleiben (A-08). Die Aktion steht im Protokoll (B-07). | Muss |

**Rollen** (je Konto genau eine, B-01; geplante Besetzung: 3 Kommandanten, 2 Admins, 2–4 im Vorstand, mehrere Personen in der Redaktion, alle übrigen Aktiven als Mitglied)

| Rolle | Für wen | Bereiche | Darf |
| --- | --- | --- | --- |
| Admin | Webmaster/in und eine zweite Person (A-08), geplant 2 | Freigabe, Einsätze, Inhalte (Beiträge, Termine, Seiten, Planung), Lernen, Mitglieder, System | Alles, auch Mitglieder einladen, Rollen vergeben, Rundmails (B-31), Einstellungen und Schnittstellen, Inhalte nach Nachfrage löschen. Ausnahme: sieht keine Lernergebnisse anderer und legt keine Lernthemen an (E-05, E-09) |
| Kommandant | Kommandant und Stellvertretung, geplant 3 | Freigabe, Einsätze, Inhalte (Beiträge, Termine, Seiten, Planung), Lernen (mit Lernstand), Mitglieder | Beiträge, Einsätze und Änderungen veröffentlichen, Einsätze von Hand anlegen, alles bearbeiten und ausblenden, Seiten pflegen, Fahrzeuge und Geräte hinzufügen und entfernen, Instagram-Post auslösen, Lernthemen anlegen, den Lernstand aller sehen; wie die Redaktion alle Beiträge, zusätzlich alle Einsatzberichte; Inhalte nach Nachfrage löschen (30 Tage Papierkorb, B-16); Mitglieder einladen, Rollen vergeben (außer Admin) und Konten deaktivieren; Rundmails schreiben und verschicken (B-31, unter „Mitglieder“); Termine pflegen (B-35, unter „Inhalte“) |
| Vorstand | Vorsitz, Stellvertretung, Kasse, Schriftführung, geplant 2–4 | Inhalte (Termine, Seiten), Lernen, Mitglieder (nur Nachwuchs und Rundmails) | Verein mit Vorstandschaft, Chronik und Fahrzeuge pflegen – Änderungen sofort online –, neue Fahrzeuge anlegen (nicht entfernen); Rundmails schreiben und verschicken (B-31); Termine pflegen (B-35); Nachwuchs-Zahlen sehen (B-36); lernen wie ein Mitglied. 2-Faktor-Anmeldung empfohlen (B-04) |
| Redaktion | Pressearbeit, Aktive, auch Jugendwart, geplant mehrere | Inhalte (mit Planung), Lernen | Beiträge mit Fotos schreiben und einreichen, alle Beiträge sehen, bearbeiten (über die Freigabe) und ausblenden – Einsatzberichte nicht –, nicht selbst veröffentlichen; keine Seiten (B-21) |
| Mitglied | Alle übrigen im aktiven Feuerwehrdienst, geplant gut 40 | Lernen | Nur lesen und lernen: Themen ansehen, Tests machen, eigene Ergebnisse sehen. Keine Schreib- oder Bearbeitungsrechte (E-01) |

### 2.6 Überwachung

| ID | Anforderung | Prio |
| --- | --- | --- |
| M-01 | Ein externer Dienst prüft die Startseite alle 5 Minuten. Bei Ausfall und bei Entwarnung gehen sofort Mail und Push an die Admins. | Muss |
| M-02 | Warnung auch bei Teilfehlern: DIVERA seit über 2 Stunden gestört, Backup oder Update fehlgeschlagen, Instagram-Zugang oder Zertifikat laufen in unter 14 Tagen ab, Speicher über 80 %. | Muss |
| M-03 | Monatsbericht per Mail am 1. an Admins und Vorstand: Verfügbarkeit, Updates, Backups, Besuche (ohne Cookies), meistgelesene Seiten, Beiträge im Vergleich zum Ziel, offene Freigaben. Er endet mit „Zu tun“. | Muss |
| M-04 | Die Besucherstatistik läuft selbst gehostet, ohne Cookies und ohne Weitergabe an Dritte. | Muss |

### 2.7 Bürgerinfos

| ID | Inhalt | Prio |
| --- | --- | --- |
| C-01 | Notruf richtig absetzen (W-Fragen), Verhalten bis zum Eintreffen der Feuerwehr, Rettungsgasse. | Muss |
| C-02 | Gewarnt sein: Warn-Apps wie NINA, Bedeutung der Sirenensignale, Link zu den Isar-Pegeln. | Muss |
| C-03 | Rauchmelderpflicht und Brandschutz im Haushalt. | Muss |
| C-04 | Der Bürgertipp wechselt automatisch mit der Jahreszeit, aus einem pflegbaren Tipp-Kalender. Beispiele: Advent, Asche, Rauchmelder, Grillen, Unwetter, Trockenheit und Waldbrand, Herbststürme, Heizsaison. Dazu kommt ein Sonderhinweis für aktuelle Lagen: an/aus, Text und optionales Enddatum, rot hervorgehoben. Die Tipp-Texte gibt der Kommandant frei. | Muss |
| C-05 | Brandschutzerziehung für Kitas und Schulen, Anfrage über das Formular (Interesse „Brandschutzerziehung für Kita oder Schule“, F-06). | Soll |
| C-06 | Amtliche Warnungen für Ergolding, vom Server abgerufen, ohne Einbettung. | Kann |
| C-07 | Probealarm Bayern (2. Donnerstag im März) und Bundesweiter Warntag (2. Donnerstag im September), jeweils 11 Uhr, werden automatisch berechnet. Ab 14 Tage vorher steht ein Hinweis auf der Startseite. Die Bürgerinfos zeigen immer die nächsten Termine und die Bedeutung der Signale. Der Hinweis ist abschaltbar. | Muss |

Bürgerinfos werden jährlich geprüft. Die Erinnerung kommt über den Monatsbericht.

### 2.8 Fördermitglieder

Die Website nimmt **keine Spenden online** an: kein Konto, keine IBAN, keine Zahlungsfunktion. Spenden laufen über das Spendenformular (S-02). Das ist eine Festlegung des Projekts und muss noch vom Vorstand bestätigt werden (Abschnitt 5). Die Satzung verbietet Online-Spenden nicht, sie nennt Beiträge und Spenden als Mittel des Vereins (§ 12 Abs. 1).

Laut Satzung gilt für Fördermitglieder:

- Den Jahresbeitrag zahlen nur fördernde Mitglieder, die Höhe legt die Mitgliederversammlung fest. Kinder bis zum zwölften Lebensjahr und Ehrenmitglieder sind beitragsfrei (§ 6, § 13 Abs. 1).
- Fördernde Mitglieder haben kein Stimmrecht (§ 3).
- Der Aufnahmeantrag geht schriftlich an den Vorstand. Minderjährige brauchen die Zustimmung ihrer gesetzlichen Vertretung. Mitglied ist man mit der schriftlichen Bestätigung des Vorstands (§ 4 Abs. 2 und 3).

| ID | Anforderung | Prio |
| --- | --- | --- |
| S-01 | Seite „Fördermitglied werden“: warum, was der Beitrag bewirkt, Höhe des Jahresbeitrags. Verlinkt von Startseite, Mitmachen und Jubiläum. | Muss |
| S-02 | Downloads: „Beitrittserklärung Fördermitglied“ und „Spendenformular“ als PDF, mit Hinweis, wo sie abgegeben werden. Austauschbar im Backend, mit Datum des Stands. | Muss |
| S-03 | Dank an alle, die uns unterstützen, Sponsoren mit Logo, nur mit deren Zustimmung. | Soll |
| S-04 | Beitritt nur mit der unterschriebenen Beitrittserklärung (PDF), kein Online-Beitrittsformular, weil die Satzung einen schriftlichen Antrag verlangt (§ 4 Abs. 2). Die Seite nennt: Höhe des Beitrags laut Mitgliederversammlung, beitragsfrei bis 12 Jahre, Unterschrift der Eltern bei Minderjährigen, Mitgliedschaft ab der Bestätigung durch den Vorstand. Ob ein Online-Antrag genügen würde, prüft eine Fachperson. | Muss |

### 2.9 Redaktionsplan

Ziel: mindestens ein Beitrag pro Woche.

| ID | Anforderung | Prio |
| --- | --- | --- |
| R-01 | Plan im Mitgliederbereich mit Thema, Datum, zuständiger Person und Status, erreichbar über „Inhalte“ (B-06). | Muss |
| R-02 | Feste Formate und Jahresanlässe (Hauptversammlung, Dorffest, Steckerlfisch, Rauchmeldertag, Advent) mit Textvorlagen. | Soll |
| R-03 | Beiträge zeitgesteuert veröffentlichen (B-29), auch auf Instagram. | Muss |
| R-04 | Erinnerung an die zuständige Person 3 Tage vor dem Termin. Kommt 14 Tage lang nichts, geht ein Hinweis an den Kommandanten. | Muss |

### 2.10 Jubiläum „125 Jahre“ (2027)

Der Auftritt zeigt das Jubiläum zeitgesteuert und räumt danach selbst auf. Die Feste laut Save-the-Date des Vereins (Stand 30.11.2026):

| Datum | Fest |
| --- | --- |
| So 21.03.2027 | Fischgrillen (vorbestellen oder vor Ort) |
| Sa 24.04.2027 | Piflaser-Kuppel-Cup: Wettkampftag ab 9:30 Uhr, 12 Mannschaften im Saugschlauchkuppeln |
| So 13.06.2027 | Piflaser Blaulichttag (Tag der offenen Tür) |
| So 12.09.2027 | Traditionelles Dorffest mit Gottesdienst |

Gestaltung: Jubiläums-Schriftzug „125 Jahre Freiwillige Feuerwehr Piflas“, Gold und rote Balken (für Buttons) aus den Grafiken des Vereins (siehe `design/corporate-design.md`).

| ID | Anforderung | Prio |
| --- | --- | --- |
| J-01 | Im System-Bereich: Jubiläum an/aus und Enddatum (Standard: Ankündigung ab Oktober 2026, Ende 31.12.2027). | Muss |
| J-02 | Auf der Startseite ein Jubiläumsband über die volle Bildschirmbreite (Zierband im Urkunden-Stil: heller Goldton, goldene Doppellinie oben und unten, ohne Rand an den Seiten): Jahreszahlen „1902 – 2027“ linksbündig zwischen zwei Goldlinien mit Abstand nach unten, Überschrift, kurzer Text, jede Veranstaltung mit Datum in einer einzigen Zeile (Datumsspalte gleich breit, Titel auf einer Linie, am Handy ohne Wochentag), jede Zeile ein Link zum Beitrag der Veranstaltung (Rubrik „125 Jahre“, je ein Beitrag mit Datum, Ort, Text und Flyer) und Countdown zum nächsten Fest. Im Band ein Link „Alle Veranstaltungen im Jubiläumsjahr“ zur Seite 125 Jahre (kein Balken). Dazu ein Hinweis in der Bühne. | Muss |
| J-03 | Eigene Seite mit dem Festjahr als Zeitleiste: Rückblick bei vergangenen Festen, „Vormerken“ bei kommenden. Dazu die Flyer des Vereins zum Festjahr (Save-the-Date, Piflaser-Kuppel-Cup), groß zu öffnen, mit Bildbeschreibung. | Muss |
| J-04 | Die Termine kommen aus DIVERA (Kategorie „Jubiläum“). | Muss |
| J-05 | Nach jedem Fest wird ein Rückblick-Entwurf angelegt. | Soll |
| J-06 | Nach dem Festjahr verschwinden Bereich, Menüpunkt und Hinweis automatisch. Die Jubiläumsseite leitet dann zur Chronik weiter, keine toten Links. | Muss |
| J-07 | Aufruf zum Mithelfen und zur Fördermitgliedschaft, dazu ein Foto-Hinweis für die Feste (L-05). | Soll |

Die Jubiläumsseite muss vor dem ersten Fest (21.03.2027) online sein. Ist die Website bis dahin nicht fertig, kündigt die Übergangsseite die Termine an. Sie enthält die vier Termine seit Version 1.22.

### 2.11 Wartbarkeit ohne IT-Kenntnisse

Im Zweifel gewinnt die einfachere, verbreitetere Lösung.

| ID | Anforderung | Prio |
| --- | --- | --- |
| A-01 | Alles Veränderliche wird im Backend gepflegt, ohne Programmieren: Seitentexte, Fotos, Menü, Kontaktdaten, Impressum, E-Mail-Adresse für Anfragen, Tipp-Kalender, Sonderhinweis, Warntag-Hinweis, PDFs, Jubiläum, Partner-Links, Instagram-Verbindung, Handbuch-PDF. | Muss |
| A-02 | Geschütztes Design: Die Redaktion arbeitet mit Bausteinen. Layout, Farben und Schriften sind gesperrt. | Muss |
| A-03 | Zustands-Ampel im System-Bereich für Erreichbarkeit, Updates, Backup, DIVERA, Instagram und Zertifikat, mit Klartext und, wo möglich, einem Knopf zur Lösung. | Muss |
| A-04 | Automatische Updates und Backups, das Zertifikat erneuert sich selbst. Richtwert: 30–60 Minuten Admin-Arbeit pro Monat. | Muss |
| A-05 | WordPress-Standard und wenige bekannte, kostenlose Plugins statt Eigenbau. | Muss |
| A-06 | Das Handbuch (PDF, bebildert, Du-Form) ist Teil der Lieferung. Es erklärt jede Rolle und jeden Bereich des Mitgliederbereichs, die regelmäßigen Aufgaben, die Checkliste „Admin-Wechsel“, Notfallkontakte und häufige Fragen. Die Bildschirmfotos zeigen die echte Website, nach Phase 2 aus der Staging-Seite neu erstellt. Jede neue Funktion bekommt einen Abschnitt im Handbuch. | Muss |
| A-07 | Konten und Verträge laufen auf den Verein (Domain, Hosting, DIVERA, Meta, GitHub). Die Zugangsdaten liegen im Passwort-Tresor des Vereins, mit Notfallzugang für den Vorstand. | Muss |
| A-08 | Immer mindestens zwei Admins. Jährlich eine Übergabe-Übung mit Test der Wiederherstellung. | Muss |
| A-09 | Laientest als Abnahme: Ein Mitglied ohne IT-Kenntnisse erledigt zehn typische Aufgaben nur mit dem Handbuch. | Muss |
| A-10 | Schnittstellen austauschbar gebaut: Je Schnittstelle (DIVERA, Instagram) ein eigener Ordner mit Client (nur HTTP, Zeitlimit, Wiederholung), Zuordnung (Mapping, inkl. Datensparsamkeit D-02), Vertrag (Pflichtfelder und Typen) und README. Die API-Version ist festgelegt. Vertragstests prüfen das Mapping gegen anonymisierte Beispielantworten (Fixtures). Passt eine Antwort nicht zum Vertrag, wird nichts gespeichert (Fehler *-FMT). | Muss |
| A-11 | Diagnose und Notbetrieb im System-Bereich: je Schnittstelle Status, Fehlercode mit Klartext (DIV-401, DIV-NET, DIV-FMT, IG-EXP, IG-190, IG-FMT), Schritte „So behebst du es“, „Verbindung testen“, „Schlüssel neu eintragen“ (verdeckt, verschlüsselt gespeichert, nie wieder angezeigt) bzw. „Neu verbinden“, „Notbetrieb“ (Import pausiert, Einsätze und Termine von Hand; Instagram-Vorschau durch Profil-Link ersetzt) und „Diagnosebericht kopieren“ ohne Zugangsdaten. Besucherinnen und Besucher sehen nie eine Fehlermeldung. | Muss |
| A-12 | Reparatur-Anleitung „Schnittstellen reparieren“ (docs/betrieb/schnittstellen.md) für eine Person, die den Code hat, die Website aber nicht kennt: Aufbau, WP-CLI-Befehle (diagnose, test, dump --anonymize, notbetrieb), Fehlercodes, Schritt-für-Schritt-Reparatur bei geänderter Antwort, Nacharbeiten. Ziel: Reparatur in unter zwei Stunden. Wird bei jeder Änderung an einer Schnittstelle mitgepflegt. | Muss |
| A-13 | Umzug auf www.feuerwehr-piflas.de (Go-live): Die Testseite wird zur echten Website – dieselbe Installation mit Datenbank und Fotos, kein Neuaufbau, damit alle Inhalte aus der Testphase erhalten bleiben. Ablauf: (1) Im System-Bereich den Bestand notieren (eigene Beiträge, Einsatzberichte, Termine, Lernthemen, Fotos, Konten – ohne Beispiele). (2) Sichern nach B-25, dann Beispiele und Platzhalter löschen (B-24); der Bestand bleibt gleich, nur markierte Beispiele kommen dazu. (3) Beim Hoster www.feuerwehr-piflas.de auf diese Installation zeigen lassen, WordPress-Adresse umstellen und gespeicherte Adressen von neu. auf www umschreiben (Suchen und Ersetzen in der Datenbank, vorher Probelauf). (4) neu.feuerwehr-piflas.de leitet dauerhaft (301) auf www um; Passwortschutz der Testseite entfernen, Suchmaschinen zulassen, Prüfliste und Workflow (Ziel und Prüfung der Auslieferung) auf www umstellen. (5) Prüfen: Bestand wie nach Schritt 2, Stichproben (Beitrag mit Foto, Einsatzbericht, Lernthema, Lernstand), Anmelden mit 2-Faktor, Test-Mail, HTTPS, alte Adressen der bisherigen Website leiten weiter. (6) Rückweg: Die bisherige Website bleibt mit Backup erhalten, bis die Abnahme (Phase 7) bestanden ist; bei Problemen zeigt www wieder auf sie. (7) Danach: Testkonten löschen; eine neue Testseite bekommt nur eine Kopie ohne echte Mitgliederdaten und ohne Lernergebnisse. | Muss |
| A-14 | Postausgang im System-Bereich (nur Admins, Lastenheft 1.66): alle Mails der Website der letzten 30 Tage, neueste zuerst – Zeit, Art (Einladung, Lernen, Freigabe, Rundmail, Mitmach-Anfrage, Test-Mail, WordPress), Empfänger (die ersten Adressen und „und N weitere“), Betreff und Status „Gesendet“ oder „Fehlgeschlagen“ mit Fehlergrund; Filter „Alle“ und „Fehlgeschlagen“ mit Anzahl, je 20 Einträge, weitere mit „Weitere anzeigen“. Der Inhalt der Mails wird nicht gespeichert; bei Mitmach-Anfragen steht statt des Betreffs mit Namen nur „Mitmach-Anfrage: [Interesse]“ (F-06). Ältere Einträge löscht die Website automatisch, höchstens 500 bleiben. | Muss |
| A-15 | Zuverlässige Zustellung (Lastenheft 1.67): Alle Mails der Website gehen über ein Postfach des Vereins bei IONOS (SMTP, smtp.ionos.de, Port 587, TLS) – damit tragen sie die DKIM-Signatur und erfüllen SPF der eigenen Domain und landen nicht im Spam. Eingerichtet mit dem kostenlosen Plugin „WP Mail SMTP“ (A-05); Absender ist das Postfach (z. B. noreply@feuerwehr-piflas.de) mit dem Namen „Feuerwehr Piflas“, für alle Mails erzwungen. Postfach und Passwort legen die Admins selbst an bzw. tragen es selbst ein. Die Zustands-Ampel (A-03) zeigt „E-Mail-Versand“ gelb, solange Mails noch ohne Postfach über den Webspace gehen, sonst grün mit dem Absender. Prüfen mit Test-Mail und Postausgang (A-14). Anleitung im Handbuch (Kapitel 10.7) und in docs/betrieb/mailversand.md. Zusätzlich (Lastenheft 1.70, wirkt auch ohne Postfach): Absender noreply@ der Hauptdomain (nicht der Unter-Domain neu.), Rücklaufadresse gleich Absender, „Antworten an“ die einladende Person, persönlicher Betreff „Einladung von [Name] …“, Knopf als Text statt Bild (weniger Bild, mehr Text). Die Empfänger der ersten Mails werden gebeten, „Kein Spam“ zu wählen bzw. den Absender in die Kontakte aufzunehmen. | Muss |

### 2.12 Lernen: Inhalte, Test und Datenschutz

Anforderung des 1. Kommandanten (23.11.2026): Die Website dient zusätzlich als einfache Lernplattform für alle aktiven Mitglieder. Jeden Monat gibt es ein neues Thema (z. B. Verkehrsabsicherung, Erste Hilfe), das der Kommandant erstellt. Die Mitglieder lesen die Inhalte und machen danach einen kleinen Multiple-Choice-Test. Ziel: Alle Aktiven bilden sich selbständig und regelmäßig fort, die Kommandanten behalten langfristig den Überblick über den Wissensstand. Das Lernen ergänzt Ausbildung, Übungsabende und Unterweisungen, es ersetzt sie nicht (L-17).

| ID | Anforderung | Prio |
| --- | --- | --- |
| E-01 | Rolle „Mitglied“: nur lesen und lernen. Die untere Leiste zeigt nur „Lernen“. Keine Schreib- oder Bearbeitungsrechte, keine Freigabe, kein Zugriff auf andere Bereiche – serverseitig geprüft. Einladung wie bei B-01 durch einen Admin, mit dem Häkchen „Aktiver Feuerwehrdienst“ (E-10). Alle anderen Rollen sehen „Lernen“ ebenfalls und können mitlernen. | Muss |
| E-02 | Ein Thema besteht aus Titel, Monat, Symbol, Einleitung, Abschnitten (Überschrift, Text und optional ein Bild, E-29), „Das Wichtigste“ als Merksätze, Links zum Weiterlernen, Quelle mit Stand, „Fachlich geprüft: Name“, Sicherheitshinweis (E-12) und Test (E-06). Ablauf für Mitglieder: E-17. | Muss |
| E-03 | Ein Thema je Monat. Am Monatsersten wird das geplante Thema automatisch „Thema des Monats“, vorher ist es für Mitglieder unsichtbar. Frühere Themen bleiben mit Test abrufbar. Fehlt für den laufenden oder nächsten Monat ein veröffentlichtes Thema, sehen die Kommandanten einen Hinweis. | Muss |
| E-04 | Material der Staatlichen Feuerwehrschulen Bayern (Feuerwehr-Lernbar, Merkblätter der Feuerwehrschulen), der DGUV und anderer Stellen wird in eigenen Worten zusammengefasst und verlinkt, nicht kopiert und nicht eingebettet (N-01, L-14). Links nur mit https://, sie öffnen sich in einem neuen Fenster. Die Quelle mit Stand ist Pflicht. Lerninhalte verwenden nur offizielle Fachbegriffe aus Feuerwehr und Rettungsdienst (z. B. Warnschutzkleidung nach DIN EN ISO 20471, Vorwarnung, Herzdruckmassage, Kennleuchten für blaues Blinklicht). | Muss |
| E-05 | Themen anlegen, jederzeit bearbeiten (auch nach der Veröffentlichung, E-32), kopieren und ausblenden: nur Kommandanten, im Themenplan (E-26) mit dem Themen-Assistenten (E-30) und den Hilfen aus E-27, ohne Programmieren (A-01). „Als Entwurf speichern“ oder „Veröffentlichen“ (für einen späteren Monat: geplant). Veröffentlichen nur mit vollständigen Pflichtangaben und dem Pflicht-Häkchen „Ich habe den Inhalt fachlich geprüft. Quellen sind angegeben, fremde Texte und Bilder sind nicht ohne Erlaubnis kopiert.“ Je Monat ein veröffentlichtes Thema. Ausblenden statt Löschen, die Ergebnisse bleiben bis zur Löschfrist (E-11); Löschen nur durch Admins (B-16). Verlauf (B-07) und Rückgängig (B-17). | Muss |
| E-06 | Test: genau 5 Fragen mit je 2 bis 4 Antworten, genau eine richtig, jede mit kurzer Erklärung. Bestanden ab 4 von 5 richtigen Antworten. Beliebig oft wiederholbar, ohne Zeitlimit. Ablauf und Rückmeldung: E-18, E-19. Die Vorschau eines Entwurfs speichert kein Ergebnis. | Muss |
| E-07 | Eigener Lernstand: Jede Person sieht nur ihre eigenen Ergebnisse – je Thema „geschafft“, „noch nicht geschafft“ oder „offen“ (Darstellung E-20, E-22). Ein Testversuch lässt sich nicht rückgängig machen (Ausnahme von B-17). | Muss |
| E-08 | Lernstand (nur Kommandanten): je Thema Teilnahme (x von y, in %), Zahl der Bestandenen, Durchschnitt im ersten Versuch, „Welche Fragen waren schwer?“ (Anteil falscher Antworten im ersten Versuch), Verlauf der Teilnahme über die Monate und eine Übersicht pro Person für die letzten vier Themen (✓ bestanden, ✗ versucht, – offen). Jedes frühere Thema ist auswählbar. Ein Export für die Ausbildungsplanung ist Kann und erst nach Klärung von L-15 erlaubt. | Muss |
| E-09 | Sichtbarkeit: Einzelergebnisse sehen nur die Person selbst und die Kommandanten – keine Admins, keine Redaktion, niemand öffentlich, auch nicht über Monatsbericht, Diagnosebericht oder Exporte. Keine Rangliste, keine Veröffentlichung, keine Weitergabe. Technisch: eigene Tabelle, Zugriff nur über eine Rechteprüfung „Lernstand sehen“, die nur die Rolle Kommandant hat. Hinweis im Lernstand: zur Planung von Übungen, nicht zur Bewertung Einzelner. | Muss |
| E-10 | Wer zählt: alle Konten mit dem Häkchen „Aktiver Feuerwehrdienst“. Der Admin setzt es bei der Einladung und kann es ändern; Konten ohne Häkchen sind in der Kontenliste gekennzeichnet. | Muss |
| E-11 | Datensparsam: gespeichert werden nur Konto, Thema, Zeitpunkt, gegebene Antworten, Punktzahl und „bestanden“. Ergebnisse werden nach 3 Jahren automatisch gelöscht (Annahme, L-15), beim Austritt (B-08) sofort. | Muss |
| E-12 | Hinweise: Auf „Lernen“ ein aufklappbarer Hinweis „Wer sieht meine Ergebnisse?“ (freiwillig, nur Kommandanten, keine Rangliste, Löschfrist, ersetzt keine Ausbildung und keine Unterweisung). Auf jeder Themenseite: „Sicherheit geht vor: Diese Lerneinheit ersetzt keine Ausbildung, keine Übung und keine Unterweisung. Im Einsatz gilt, was deine Führungskraft anordnet.“ Beispielinhalte sind als solche gekennzeichnet. | Muss |
| E-13 | E-Mail zum neuen Thema nach dem Erinnerungsplan (E-33, Standard: am Monatsersten) an alle Konten im aktiven Feuerwehrdienst: nur Titel des Themas und Link, ohne Ergebnisse; je Thema abschaltbar. Erinnerung zur Monatsmitte: E-24. | Soll |
| E-14 | Barrierefrei nach N-02: Tastatur und Vorlesesoftware, ab 360 px ohne seitliches Scrollen; die Übersicht pro Person scrollt bei Bedarf in sich. Tippflächen im Test: E-15. | Muss |

**Beispielthemen in der Demo** (Beispielinhalt, vom Kommandanten fachlich zu prüfen und mit dem aktuellen Stand der Quellen abzugleichen): Verkehrsabsicherung nach dem Merkblatt 6.003 der Staatlichen Feuerwehrschule Würzburg (Version 5.0, Stand 05/2023), Wiederbelebung nach den Leitlinien des ERC in der deutschen Fassung des German Resuscitation Council, Gefahren an der Einsatzstelle nach dem Schema AAAA-C-EEEE. Für Dezember liegt ein unfertiger Entwurf „Feuerlöscher richtig einsetzen“ bereit.

**Quellen:** [Feuerwehr-Lernbar Bayern](https://www.feuerwehr-lernbar.bayern/) · [Staatliche Feuerwehrschule Würzburg](https://www.sfs-w.de/) · [DGUV Vorschrift 49 Feuerwehren](https://publikationen.dguv.de/) · [DGUV FBFHB-037 (2024)](https://publikationen.dguv.de/regelwerk/publikationen-nach-fachbereich/feuerwehren-hilfeleistungen-brandschutz/feuerwehren-und-hilfeleistungsorganisationen/5074/fbfhb-037-absicherung-von-einsatzstellen-im-oeffentlichen-verkehrsraum-unter-beruecksichtigung-der-zu) · [German Resuscitation Council](https://www.grc-org.de/)

### 2.13 Lernen: gern und leicht (Gestaltung und Ablauf)

Es ist davon auszugehen, dass nicht alle Mitglieder gern Weiterbildungen machen und sich nicht von selbst zum Lernen anmelden. Deshalb sind einfache Bedienung und Freude am Lernen zentraler Teil des Bereichs „Lernen“ – gleichrangig mit dem Inhalt. Der Ablauf ist am Handy in einer kurzen Pause zu schaffen, lädt freundlich ein und belohnt, ohne Druck aufzubauen oder Einzelne vorzuführen (L-16).

**Leitlinien**

- **Ein Schritt, ein Knopf:** Jeder Bildschirm hat genau eine Hauptaktion („Los geht’s“, „Weiter“, „Antwort prüfen“).
- **Kurz:** ein Thema in höchstens 10 Minuten, ein Abschnitt passt auf einen Handybildschirm.
- **Freundlich:** Du-Form, ermutigende Sprache („Fast!“, „Knapp vorbei“), nie „falsch“ in Rot ohne Erklärung.
- **Sichtbarer Fortschritt:** Fortschrittsbalken, „Weiterlernen“, Serie und Jahresstand – nur für die Person selbst.
- **Kein Druck:** keine Rangliste, keine Namen anderer, keine Zeitlimits, beliebig oft wiederholbar.

| ID | Anforderung | Prio |
| --- | --- | --- |
| E-15 | Messbare Ziele: vom Anmelden bis zum ersten Lerninhalt höchstens 2 Tipps; ein Thema samt Test in höchstens 10 Minuten; alles mit einer Hand am Handy ab 360 px bedienbar; Tippflächen im Test mindestens 56 px hoch. | Muss |
| E-16 | Startseite „Lernen“: persönliche Begrüßung („Servus, Anna!“) und ein Satz je nach Stand (offen, mittendrin, geschafft); das Thema des Monats als große farbige Karte mit Symbol, Titel, Einleitung, Dauer („ca. 8 Min.“), Fragenzahl, Status und einem Hauptknopf („Los geht’s“, „Weiterlernen“ oder „Nochmal ansehen“); daneben „Kenn ich schon – direkt zum Test“. | Muss |
| E-17 | Lernen in Schritten: je Abschnitt eine Seite, dann „Das Wichtigste“ mit Links, Quelle und Sicherheitshinweis, dann der Test. Die Karte „Thema des Monats“ (E-16) ist schon der Überblick: Ihr Hauptknopf führt direkt zur ersten Seite, ohne zweites „Los geht’s“. Eine Überblicksseite gibt es nur für frühere Themen und über „Zurück“; sie zählt nicht als Schritt. Oben ein Fortschrittsbalken („Schritt 2 von 10“), unten „Zurück“ und „Weiter“ gut erreichbar. Der Fortschritt wird je Person gespeichert; „Weiterlernen“ springt an die richtige Stelle. Nach dem Bestehen beginnt das Thema wieder bei der ersten Seite. | Muss |
| E-18 | Test: eine Frage pro Bildschirm mit großen Antwortflächen. Nach „Antwort prüfen“ sofort die Rückmeldung – „Richtig!“ oder „Fast! Richtig ist: …“ – mit der Erklärung, richtige Antwort grün, gewählte falsche Antwort markiert. Dann „Nächste Frage“. | Muss |
| E-19 | Ergebnis: „Geschafft!“ mit kurzer Erfolgs-Animation (entfällt bei der Systemeinstellung „Bewegung reduzieren“) bzw. „Knapp vorbei“ mit Ermutigung, „Nochmal versuchen“ und „Inhalt nochmal lesen“. Die eigenen Antworten mit Lösung sind aufklappbar. Ist noch ein früheres Thema offen, folgt der Vorschlag „Noch eins nachholen“. | Muss |
| E-20 | Persönlicher Fortschritt: „x von y Themen geschafft“ mit Balken und die Serie „n Monate in Folge dabei“. Nur für die Person selbst sichtbar. | Muss |
| E-21 | Gemeinsames Ziel: „x von y aus dem aktiven Feuerwehrdienst haben das Thema schon geschafft“ – nur als Zahl, ohne Namen. Von den Kommandanten abschaltbar (Annahme; mit L-16 prüfen). | Soll |
| E-22 | Nachholen: offene frühere Themen stehen oben als Karten „Zum Nachholen“ mit Symbol und Status, geschaffte darunter. | Muss |
| E-23 | Jedes Thema hat ein Symbol mit Farbe (Auswahl: Verkehr, Erste Hilfe, Gefahren, Brand, Funk, Technik, Wasser, Atemschutz, Allgemein; eigene Zeichnungen, keine fremden Grafiken). Die Lesezeit wird automatisch berechnet (etwa 150 Wörter pro Minute plus 2 Minuten für die Fragen). | Muss |
| E-24 | Erinnern ohne zu nerven: Erinnerungen nur nach dem Plan der Kommandanten (E-33, Standard: eine Mail im Monat), nur an Konten, die noch etwas offen haben – ohne Ergebnisse im Text, abbestellbar. Dazu die rote Zahl am Bereich „Lernen“ (B-22). | Soll |
| E-25 | Leichter Zugang: Der Link in der Mail führt nach dem Anmelden direkt zum Thema. Mit „Auf diesem Gerät angemeldet bleiben“ bleibt ein Konto mit der Rolle Mitglied bis zu 90 Tage angemeldet (Annahme, Sicherheit prüfen; die Rolle hat keine Schreibrechte). Mitglieder brauchen keine 2-Faktor-Anmeldung (B-04). | Soll |
| E-26 | Themenplan für Kommandanten: 12 Monate auf einen Blick (2 zurück, 9 voraus, der aktuelle hervorgehoben), je Monat Thema mit Symbol, Status (Entwurf, geplant, veröffentlicht, ausgeblendet) und Teilnahme oder „Noch kein Thema · + Thema für …“. Je Thema: Bearbeiten, Ansehen (Vorschau wie bei Mitgliedern, speichert keine Ergebnisse), Kopieren (z. B. ein Thema aus dem Vorjahr, landet im nächsten freien Monat), Ausblenden bzw. Einblenden. Ältere Themen aufklappbar. Löschen nur durch Admins (B-16). | Muss |
| E-27 | Hilfen beim Anlegen: Themenideen zum Antippen (setzen Titel und Symbol; Liste im Backend pflegbar, A-01), Symbolwahl, Tipps für gute Themen und Fragen, Anzeige der Lesezeit und „Noch offen zum Veröffentlichen: …“, das alle fehlenden Angaben auf einmal nennt. | Muss |
| E-28 | Abnahme mit Laien (wie A-09): Drei Mitglieder ohne Einweisung schaffen ein Thema am eigenen Handy in höchstens 10 Minuten und würden es „gern wieder“ machen; ein Kommandant legt nur mit dem Handbuch ein Thema an und plant es für den nächsten Monat. | Muss |
| E-29 | Bilder und Skizzen: Je Abschnitt ein Bild, am besten eine einfache Skizze (z. B. Abstände, Handposition, Merkschema). Hochladen wie B-11 (verkleinert, Standortdaten entfernt), Bildbeschreibung Pflicht (N-02). Nur eigene Zeichnungen und Fotos – fremde Grafiken, etwa aus Merkblättern, nur mit schriftlicher Erlaubnis (L-14); keine erkennbaren Einsatzbetroffenen oder Kennzeichen. Das erste Bild eines Themas erscheint auch auf dessen Startseite. Die Demo enthält fünf eigene Beispielskizzen (Verkehrsabsicherung, Wiederbelebung, Gefahrenschema), erzeugt mit `tools/sketches.py`; sie sind fachlich zu prüfen wie der übrige Beispielinhalt. | Muss |
| E-30 | Themen-Assistent für Kommandanten: Anlegen und Bearbeiten in 7 Schritten – 1. Thema und Vorlage, 2. Worum geht’s?, 3. Schritt für Schritt, 4. Das Wichtigste, 5. Prüfung, 6. Quelle und Prüfvermerk, 7. Vorschau und Freigabe. Am Rechner links die Schrittliste mit Häkchen und Fortschritt, in der Mitte nur der aktuelle Schritt, rechts eine Live-Vorschau, wie die Mitglieder es am Handy sehen. Am Handy ein Schritt pro Bildschirm mit festen Knöpfen „Zurück“, „Weiter“ und „Entwurf speichern“. Jeder Schritt ist direkt anwählbar. Vorlagen je Themenart (Gerätekunde, Einsatztaktik, Gefahren und Eigenschutz, frei) schlagen Abschnittsüberschriften vor, ohne Eingaben zu überschreiben. Der Zwischenstand wird bei jeder Eingabe auf dem Gerät gesichert und beim nächsten Öffnen zum Wiederherstellen angeboten. Tastenkürzel am Rechner: Strg+Enter nächster Schritt, Alt+N neuer Abschnitt, Alt+1 bis Alt+4 markiert die richtige Antwort der Frage. Fragentyp je Frage: Auswahl (2 bis 4 Antworten) oder Richtig/Falsch. Der Schritt „Prüfung“ zeigt, was automatisch ausgewertet wird (E-06, E-08, E-09, E-19, E-24), und gibt Hinweise zur Fragenqualität (richtige Antwort auffällig länger als die anderen, doppelte Antworten, fehlende Erklärung) – als Hinweis, nicht als Sperre. Schritt 7 nennt alles Offene mit Sprung zum passenden Schritt. | Muss |
| E-31 | Übersicht „Lerninhalte“ für Kommandanten: alle Themen an einem Ort mit Suche (Titel, Text, Fragen, Quelle) und Filtern Aktuell, Geplant, Entwürfe, Vergangen, Ausgeblendet (je mit Anzahl). Je Thema Symbol, Monat, Status, Versionsnummer, zuletzt geändert (wann, von wem), Teilnahme und die Knöpfe „Bearbeiten“ und „Versionen“; im Menü Ansehen wie Mitglieder, Kopieren, In anderen Monat verschieben (je Monat ein veröffentlichtes Thema), Aus- und Einblenden, Lernstand und eine Druckansicht (als PDF speichern) für den Übungsabend. Hinweise „Änderung im Entwurf“ und „Quelle älter als 2 Jahre – prüfen“. Der Themenplan (E-26) ist die zweite Ansicht „12 Monate“. | Muss |
| E-32 | Versionen und Bearbeitungshistorie: Jedes Speichern ergibt eine Version mit Zeit, Person, Art der Änderung und optionaler Notiz („Was hast du geändert?“). Jede Version lässt sich ansehen, mit einer anderen vergleichen (Gelöschtes rot durchgestrichen, Neues grün, Unverändertes zusammengefasst) und wiederherstellen; Wiederherstellen erzeugt eine neue Version und überschreibt nichts. Veröffentlichte Themen bleiben beim Bearbeiten online: „Änderung veröffentlichen“ (sofort sichtbar) oder „Als Änderungsentwurf speichern“ (online bleibt die bisherige Fassung, bis die Änderung veröffentlicht oder verworfen wird); eine wiederhergestellte Version wird bei veröffentlichten Themen zum Änderungsentwurf. Haben schon Mitglieder den Test gemacht und ändern sich die Fragen, fragt der Assistent: „Nur Text verbessert“ (Ergebnisse bleiben gültig) oder „Test inhaltlich geändert“ (bisherige Ergebnisse bleiben bestehen, der Lernstand kennzeichnet sie als „vor Änderung“ und wertet schwere Fragen und Schnitt nur mit Versuchen danach aus). | Muss |
| E-33 | Erinnerungen an offene Lernthemen, verwaltet von den Kommandanten unter „Lerninhalte“ → „Erinnerungen“: Standard ist nur eine Mail am 1. des Monats (18:00 Uhr) an alle im aktiven Feuerwehrdienst, die etwas offen haben. Auf Wunsch weitere Stufen – „Erinnerung“ an einem Tag im Monat und „Letzte Erinnerung“ einige Tage vor Monatsende, nur an alle, die das Thema noch nicht geschafft haben –, höchstens vier im Monat; Uhrzeit; offene Themen der letzten 0 bis 3 Monate mit erwähnen. Jede Mail zeigt alle offenen Lerneinheiten als Karten mit Link direkt zum Thema und den Knopf „Jetzt lernen“ (B-27). „Vorschau“, „Test-Mail an mich“ und „Jetzt erinnern“ (mit Nachfrage an der Stelle, N-15). „Zuletzt verschickt“ zeigt nur Zeit, Art und Anzahl, keine Namen. Jede Stufe geht pro Monat höchstens einmal raus; wer Erinnerungen abbestellt hat (E-24), bekommt keine. Das Häkchen „E-Mail am Monatsersten“ eines Themas (E-13) gilt für die Mail „Neues Thema“. | Muss |

## 3. Nicht-funktionale Anforderungen

| ID | Thema | Anforderung |
| --- | --- | --- |
| N-01 | Datenschutz | Keine externen Ressourcen: Schriften selbst gehostet, kein Google Analytics, keine Einbettungen von Social Media oder Karten. Damit ist kein Cookie-Banner nötig. |
| N-02 | Barrierefreiheit | WCAG 2.2 AA als Ziel: Kontraste, Alt-Texte, Tastaturbedienung mit Sprunglink „Zum Inhalt“, Tippziele mindestens 44 px. |
| N-03 | Mobile first | Voll bedienbar ab 360 px Breite, ohne seitliches Scrollen, auch bei langen Wörtern und Adressen. |
| N-04 | Performance | Lighthouse ≥ 90 mobil, Bilder als WebP/AVIF in mehreren Größen, Seiten-Cache. |
| N-05 | Sicherheit | 2FA, Login-Drosselung, Zugangsschlüssel in wp-config.php, HTTPS, Security-Header. Eingaben werden immer als Text ausgegeben, nie als HTML oder Skript. Jede schreibende Aktion prüft Rolle und Nonce auf dem Server, auch wenn kein Knopf dafür sichtbar ist (B-03). Externe Links nur mit https://, geprüft beim Speichern und bei der Ausgabe. Begrenzung von Änderungen: höchstens 30 Speichervorgänge je Person in 10 Minuten, danach Hinweis „Bitte warte ein paar Minuten“; Höchstlängen der Felder (B-20). |
| N-06 | Betrieb | Tägliches Backup auf externen Speicher, Wiederherstellung regelmäßig getestet. |
| N-07 | Kosten | Keine laufenden Kosten über das Hosting hinaus, ggf. wenige Euro für Backup-Speicher. Ausnahme: Variante B (4.3). |
| N-08 | Design | Vereinsfarben Rot #C50E1F, Gelb #EEE544, Grau #4B4B4D (Corporate Identity), Logo aus dem Briefpapier, Roboto bzw. Roboto Condensed. Die Demo ist freigegebene Grundlage (Projektdokument „Corporate Design“). Buttons haben die Form des schrägen Balkens (`balken-schraeg.svg`, 20,6°), die Schrift bleibt gerade. Wichtige Buttons und Hervorhebungen siehe N-14. |
| N-09 | Ansprache | Durchgehend Du-Form, auch im Mitgliederbereich, in Mails, Rechtstexten und im Handbuch. |
| N-10 | Bildrechte | Standardnachweis „Fotos: Feuerwehr Piflas“. Fremde Fotos nur mit schriftlicher Erlaubnis. |
| N-11 | Tests | Die Prüfungen der Demo-Testsuite sind die Abnahmeliste: Rollen, Anonymisierung, Freigabe-Sperre, keine externen Anfragen, Darstellung ab 360 px, Robustheit gegen fehlerhafte Eingaben. Dazu Sicherheits- und Ausfalltests (test_security.py): Rechte je Rolle und Aktion, Schadcode in allen Formularen, Anmelde-Sperre, gestörte Schnittstellen, Doppelklicks. Welche ID welche Prüfung hat, steht in demo/ABDECKUNG.md; dort ist für jede ID auch die Prüfung in der echten Website festgelegt. |
| N-12 | SEO | Saubere Adressen, Sitemap, strukturierte Daten für Organisation und Termine. |
| N-13 | Alle ansprechen | Alle werden gleichermaßen angesprochen – selbstverständlich, nicht aufdringlich. Wo die Wahl besteht: (1) neutrale Formen zuerst (Mitglieder, Team, Redaktion, Ansprechperson, alle, die helfen). (2) Sonst beide Formen ausgeschrieben (Bürgerinnen und Bürger), in knappen Beschriftungen mit Schrägstrich (Webmaster/in). (3) Keine Sternchen oder Doppelpunkte – besser lesbar und für Vorleseprogramme. Ausnahmen: „Kommandant“ statt „Kommando“, weil ein Kommandant die Feuerwehr leitet, und „Admin“ statt „Administration“. Feuerwehrfunktionen heißen wie in den Feuerwehr-Dienstvorschriften (FwDV) und den bayerischen Vorschriften, z. B. Gruppenführer, Maschinist, Atemschutzgeräteträger, Jugendwart. Rollen auf der Website: Admin, Kommandant, Redaktion, Mitglied. Fotos und Bildbeschreibungen zeigen, wo möglich, ganz unterschiedliche Leute. Auf „Mitmachen“ steht ausdrücklich: „Bei uns sind alle willkommen.“ Statt „Frauen und Männer“ heißt es „alle“ (Lastenheft 1.63). Gilt auch für Mails, Handbuch und Textvorlagen; die Demo-Testsuite prüft auf rein männliche Formen außerhalb dieser Ausnahmen. |
| N-14 | Balken-Grafik | Die Grafik `balken-design-ff-piflas.svg` ist Teil der Corporate Identity (auch auf Kleidung und Fahrzeugen). Sie wird nie gestaucht, abgeschnitten oder sonst in ihrem Charakter verändert, immer im Seitenverhältnis 298,7 : 44,2. Rote Balken mit Fransen gibt es **nur für Buttons** (Haupt-Aufruf, höchstens einer je Abschnitt, z. B. „Mitmachen“, „Schnuppern kommen“, „Ich bin interessiert“), nicht für andere Elemente: Jahreszahlen stehen im goldenen Rahmen (J-02), „125 Jahre · Festjahr 2027“ als goldenes Etikett, „Neu im Fuhrpark“ als Etikett. **Grundregel für alle roten Balken:** links die ganze Grafik (Fransen links), direkt nach den Fransen der Text, rechts rot durchgehend bis zum rechten Bildschirmrand. Alle Balken sind gleich hoch (48 px) und reichen etwa drei Viertel der Inhaltsbreite nach links: Die Fransen beginnen ein Viertel der Inhaltsbreite rechts von der linken Textkante des Abschnitts. Reicht der Platz nicht (z. B. am Handy), rückt der Balken nach links, bis der Text 16 px vor dem rechten Bildschirmrand endet; die Fransen laufen dann links über den Rand hinaus, am Handy steht der Text auf dem glatten roten Ende der Grafik. Die Grafik selbst bleibt unverändert, der Text immer ganz sichtbar, die Seite lässt sich nicht seitlich verschieben. Das einfache Parallelogramm nur, wenn nicht einmal der Text Platz hat. Einzige Ausnahme: der Balken „Mitgliederbereich“ auf der Anmeldeseite (N-15) – kein Button, der Text steht direkt nach den Fransen. Die Grafik ist Schmuck und für Vorlesesoftware ausgeblendet; Tippfläche und Kontrast wie N-02. Ausnahme Formularkarte (z. B. „In 30 Sekunden melden“): Dort reicht das Rot nur etwa 24 px über den rechten Kartenrand hinaus, nicht bis zum Bildschirmrand. |
| N-15 | Keine Popups | Keine Browser-Dialoge (Bestätigen, Hinweis), keine Overlays oder Fenster, die sich über die Seite legen. Nachfragen erscheinen direkt an der Stelle, an der geklickt wurde, Meldungen unten als Leiste. |
| N-15 | Anmeldeseite | Die Anmeldeseite für Mitglieder (auch „Passwort vergessen“, Einladungslink und 2-Faktor-Abfrage) ist im Vereinsdesign: am Rechner links das Foto vom Gerätehaus mit „Für Piflas im Einsatz.“, rechts Vereinslogo (Link zur Startseite), Balken „Mitgliederbereich“ und das Anmeldeformular; am Handy das Foto oben. Der Balken hat die Fransen links, beginnt mit Abstand zum Foto und ist rot bis über den rechten Bildschirmrand verlängert; am Handy laufen die Fransen links über den Rand, der Text bleibt ganz sichtbar (N-14). Das Foto ist das Bühnenfoto der Startseite. Keine Sprachauswahl, kein WordPress-Logo. |
| N-16 | Einheitliche Bedienung | Alle Bereiche im Mitgliederbereich folgen demselben Aufbau (Lastenheft 1.64): (1) oben der Titel des Bereichs und – wo es etwas anzulegen gibt – die Hauptaktion als roter Knopf („+ Beitrag“, „+ Einsatz“, „+ Termin“, „+ Einladen“); (2) ein Umschalter für Teilbereiche, wo es mehrere gibt (z. B. Beiträge · Termine · Seiten); (3) Suche und Status-Reiter mit Anzahl; (4) Listen mit derselben Zeile (Bild, Titel, Status als Farbe, Angaben, „⋯“ klappt die Aktionen direkt darunter auf); (5) am Rechner die Liste links und das Gewählte rechts, am Handy als eigene Ansicht mit „← Zur Übersicht“; (6) Nachfragen an der Stelle (N-15) und „Rückgängig“ nach jeder Änderung (B-17); (7) eine rote Zahl an der unteren Leiste nur für echte Aufgaben (B-22). Gleiche Aktionen heißen überall gleich (Bearbeiten, Ansehen, Ausblenden, Löschen, Wiederherstellen, Veröffentlichen, Verwerfen). | Muss |

### 3.1 Rechtlicher Rahmen

Die Freiwillige Feuerwehr ist eine Einrichtung des Marktes Ergolding (Art. 4 BayFwG). Der Verein unterstützt sie (Art. 5 BayFwG) und betreibt die Website. Einsatzinformationen brauchen deshalb die Zustimmung von Kommandant und Markt. Dies ist keine Rechtsberatung. Vor dem Go-live prüft eine Fachperson für Datenschutz oder Recht, z. B. über den LFV Bayern.

| ID | Grundlage | Anforderung | Umsetzung |
| --- | --- | --- | --- |
| L-01 | Art. 4, 5 BayFwG | Verein betreibt, Kommandant gibt frei, schriftlich mit dem Markt abgestimmt | Impressum, Freigabe; Vereinbarung offen |
| L-02 | Verschwiegenheit (Art. 20 GO, Merkblatt StMI) | Keine vertraulichen Einsatzdetails | D-02, W-04; Freigabe-Mails ohne Inhalte (W-09) |
| L-03 | DSGVO / BayDSG | Keine erkennbaren Personen, Kennzeichen oder Objekte; Ort nur als Ortsteil bzw. Gemeinde | Anonymisierung; Test „keine Adressen“ |
| L-04 | Pietät | Bei Verletzten oder Toten erst nach Information von Polizei und Angehörigen | W-05 |
| L-05 | DSGVO Art. 6, 13, 21; KUG | Fotos von Festen und Übungen: vorher informieren, Widerspruch beachten, Kinder nur mit Einwilligung der Eltern | Foto-Hinweis, Pflicht-Häkchen, Fotoverwaltung |
| L-06 | Urheberrecht | Nur Fotos mit geklärten Rechten | Bildnachweis, N-10 |
| L-07 | § 5 DDG, § 18 MStV; Satzung § 9 Abs. 2 | Vollständiges Impressum. „Vertreten durch“ nennt den Vorsitz und die Stellvertretung; laut Satzung vertritt jeweils eine dieser Personen den Verein zusammen mit einem weiteren Mitglied der Vorstandschaft (§ 8 Abs. 1 Nr. 1–6) | Namen offen |
| L-08 | DSGVO Art. 13, 26, 28 | Datenschutzerklärung (Hosting, Formulare, Konten, Einsätze, Fotos, Instagram-Insights); Verträge zur Auftragsverarbeitung mit Hoster und DIVERA | Text in der Demo; Verträge offen |
| L-09 | TDDDG § 25 | Keine Cookies beim Besuch, keine Drittanbieter | N-01; Test „keine externen Anfragen“ |
| L-10 | Festlegung des Projekts (Satzung § 12 lässt Spenden zu), AO | Keine Spenden online | 2.8; Test „keine IBAN“ |
| L-11 | Jugendschutz | Hinweis für unter 16-Jährige, Jugendfotos nur mit Einwilligung der Eltern | F-06, F-07 |
| L-12 | BFSG / BayBITV | Vermutlich nicht verpflichtend; Ziel trotzdem WCAG 2.2 AA | N-02 |
| L-13 | Haftung für Links | Externe Links erkennbar, Hinweis im Impressum | F-09 |
| L-14 | Urheberrecht (UrhG) | Lehrmaterial der Feuerwehrschulen, der DGUV und anderer nur verlinken; Texte, Grafiken oder Bilder nur mit schriftlicher Erlaubnis übernehmen | E-04, Pflicht-Häkchen E-05 |
| L-15 | DSGVO Art. 5, 6, 13, 26/28; BayDSG | Lernergebnisse sind personenbezogene Daten: Verantwortlichen klären (Verein als Betreiber, Markt als Träger der Feuerwehr, ggf. Vereinbarung), Rechtsgrundlage festlegen (Annahme: freiwillige Teilnahme mit Transparenzhinweis), Zweck nur Ausbildungsplanung, Löschfrist, Information der Mitglieder, Eintrag im Verzeichnis der Verarbeitungstätigkeiten, Verpflichtung der Admins mit Datenbankzugriff | E-09 bis E-12; Datenschutzhinweis ergänzen; offen (5) |
| L-16 | Ehrenamt, Persönlichkeitsrecht | Keine Leistungs- oder Verhaltenskontrolle, keine Rangliste, kein Druck; Nicht-Teilnahme hat keine Folgen | E-07, E-09, E-12 |
| L-17 | DGUV Vorschrift 49 (§ 8 Unterweisung), FwDV 2, BayFwG | Ausbildung und jährliche, dokumentierte Unterweisung bleiben Aufgabe der Feuerwehr vor Ort; das Lernen ersetzt sie nicht und darf Merkblättern und Dienstvorschriften nicht widersprechen | E-05 (fachlich geprüft, Quelle mit Stand), E-12 |
| L-18 | DSGVO Art. 6, 7, 21; UWG § 7 | Rundmails an Benutzer gehören zur Vereins- und Feuerwehrarbeit; zusätzliche Adressen nur mit Einwilligung der Person (z. B. Partnerfeuerwehr, Fördermitglied auf Wunsch), keine Werbung an Fremde; jede Mail mit Abmelde-Link, Abmeldung wirkt sofort; Empfänger als Einzelmails (keine offenen Verteiler); verschickte Rundmails nach 12 Monaten gelöscht | B-32, B-33 |

Für den Bereich „Lernen“ (L-14 bis L-17) prüft zusätzlich eine Fachperson für Datenschutz, wer verantwortlich ist und auf welcher Rechtsgrundlage Ergebnisse gespeichert werden; Fragen zu Unterweisung und Ausbildung klärt der Kommandant mit dem Kreisbrandrat bzw. der KUVB.

**Quellen:** [Bayerisches Feuerwehrgesetz](https://www.gesetze-bayern.de/Content/Document/BayFwG/true) · [StMI: Merkblatt Verschwiegenheitspflicht](https://www.stmi.bayern.de/media/a-z/feuerwehr/bestimmungen-im-feuerwehrwesen/Merkblatt_%C3%BCber_die_Verschwiegenheitspflicht_.pdf) · [BayLDA: FAQ Bilder und Verein](https://www.lda.bayern.de/media/FAQ_Bilder_und_Verein.pdf) · [LfDI Rheinland-Pfalz: Einsatzberichte im Internet](https://www.datenschutz.rlp.de/themen/fallboerse/buergerdienste-soziales-gesundheit-ordnungsverwaltung) · [DSK: FAQ Fanpages](https://www.Datenschutzkonferenz-online.de/media/oh/20221121_oh_Fanpages_FAQ_Stand2022_11_21.pdf) · [Plugin Einsatzverwaltung](https://wordpress.org/plugins/einsatzverwaltung/)

## 4. Infrastruktur

### 4.1 Überblick

WordPress auf dem Vereins-Hosting ist das Herzstück. Dort pflegen die Mitglieder die Inhalte. Ein eigenes Plugin holt Einsätze und Termine aus DIVERA und postet auf Instagram. GitHub dient nur der Entwicklung: Dort liegt der Code, nicht die Inhalte.

*[Architekturdiagramm: DIVERA, WordPress, Instagram, Mitglieder, GitHub, Website-Besuch – siehe Online-Dokument bzw. PDF]*

**So entsteht ein Einsatzbericht:**

1. DIVERA meldet einen Alarm, und das Plugin legt einen anonymisierten Entwurf an.
2. Der Kommandant bekommt eine Nachricht.
3. Wer freigeben darf, ergänzt bei Bedarf Text und Foto, setzt das Pflicht-Häkchen und veröffentlicht.
4. Frühestens 2 Stunden nach dem Alarm erscheint der Bericht, auf Wunsch auch auf Instagram.

**Bausteine**

| Baustein | Wahl | Zweck |
| --- | --- | --- |
| CMS | WordPress | Konten, Beiträge, Seiten, Mediathek |
| Theme | Eigenes Block-Theme „ff-piflas“ | Design nach der Demo, geschützte Bausteine |
| Einsatzberichte | Plugin Einsatzverwaltung | Einsatzliste |
| Eigenes Plugin | „ff-piflas-connect“ | Rollen, Einladungen, DIVERA, Freigabe, Instagram, Foto-Bereinigung und -Übersicht, System-Bereich, Handbuch-Link |
| Weitere Plugins | z. B. Two Factor, UpdraftPlus, Simple History, Enable Media Replace | 2FA, Backup, Protokoll, Foto ersetzen; Auswahl in Phase 0 |

**Hosting muss bieten:** PHP ≥ 8.2, MySQL ≥ 8 oder MariaDB ≥ 10.6, einen echten Cronjob, SFTP, SMTP, mindestens 5 GB Speicher und eine Subdomain für die Testseite (Staging).

**Zugangsdaten** für DIVERA, Instagram und SMTP stehen nur in `wp-config.php`, nie im Repository oder in der Datenbank.

**Entwicklung:** Möglich lokal oder auf einer eigenen VM, die als Werkbank und Testserver dient. Der Code liegt trotzdem auf GitHub. Auf der VM laufen keine echten Mitgliederdaten, die Testseite ist passwortgeschützt und nicht für Suchmaschinen sichtbar. Die echte Website läuft nie auf der VM.

### 4.2 Referenz-Demo, Handbuch und Dokumente

Bei Widersprüchen gilt das Lastenheft. Demo und Handbuch werden dann angepasst.

| Dokument | Wofür | Wo |
| --- | --- | --- |
| Lastenheft (dieses Dokument) | Was gebaut wird | Online-Dokument, Claude-Projekt, PDF |
| Demo v20 | Verbindliche Vorlage für Aufbau, Texte und Abläufe. Statisch, ohne Datenbank; Demo-Steuerung und Schnell-Anmeldung gibt es nur dort. | Artefakt-Link, Backup |
| Testsuite (738 + 68 Prüfungen) und Abdeckungsliste | Abnahmeliste für die echte Website | GitHub, Backup (`demo/test_app.py`, `demo/test_security.py`, `demo/ABDECKUNG.md`) |
| Anleitung „Schnittstellen reparieren“ | Reparatur von DIVERA und Instagram durch die Technik (A-12) | GitHub, Backup (`betrieb/schnittstellen.md`) |
| Handbuch Mitgliederbereich 1.20 | Anleitung für alle Rollen (A-06), in der Demo nach dem Anmelden verlinkt | PDF, Backup |
| Corporate Design | Logo, Farben, Schrift | Claude-Projekt |
| Backup-Paket mit WEITERMACHEN.md | Alles, um später weiterzuarbeiten | ZIP |

### 4.3 Betrieb & Betreuung

Eine Website mit Mitgliederkonten braucht laufende Betreuung. Die heute verantwortliche Person hat dafür keine Zeit. Deshalb wird vor Phase 1 eine Variante gewählt:

| Variante | Technik betreut | Aufwand Verein | Funktionen | Kosten |
| --- | --- | --- | --- | --- |
| A – selbst betreut | Zwei Admins | 30–60 Min./Monat, gelegentlich mehr | Alles | Nur Hosting |
| B – mit Dienstleister | Hoster oder Dienstleister | Nur Inhalte und Freigaben | Alles | Monatsgebühr (Angebote einholen) |
| C – Website-Kit LFV Bayern | Landesfeuerwehrverband | Nur Inhalte | Voraussichtlich ohne DIVERA, Freigabe, eigenes Design und Instagram-Post (zu prüfen) | Zu prüfen |

Empfehlung: A, oder B, wenn sich keine zwei Admins finden.

## 5. Offene Punkte

**Entscheidungen**

- [ ] Betriebsvariante (4.3) und zwei Admins
- [ ] Erstbesetzung der Rollen (geplant: 3 Kommandanten, 2 Admins, mehrere Personen in der Redaktion, alle übrigen Aktiven als Mitglied)
- [ ] Wer pflegt Vorstandschaft und Vereinstexte? Die Satzung regelt die Website nicht. Nach § 9 Abs. 1 ist der Vorstand zuständig, also entscheidet er. Bis dahin gilt die Annahme: wie alle Inhalte – Redaktion reicht ein, Kommandant oder Admin gibt frei (B-21).
- [ ] Vorstand bestätigt: keine Spenden online (2.8, L-10). Die Satzung lässt Spenden zu (§ 12 Abs. 1).
- [ ] Vereinsname: Satzung § 1 „Freiwillige Feuerwehr Piflas e.V.“, Website bisher „Feuerwehr Piflas e.V.“. Mit dem Vereinsregister (VR 1115) abgleichen, dann Impressum und Texte angleichen.
- [ ] Fahrzeuge entfernen auch durch Kommandanten (Ausnahme von B-16) bestätigen
- [ ] Abstimmung mit dem Markt Ergolding (L-01), dabei auch klären, ob die Sirenen bei Probealarm und Warntag mitmachen (C-07)
- [ ] Online-Antrag für Fördermitglieder: Satzung § 4 Abs. 2 verlangt einen schriftlichen Antrag. Bis eine Fachperson prüft, ob ein Online-Formular genügt, nur PDF (S-04).
- [ ] An welche E-Mail-Adresse gehen Mitmach-Anfragen (F-06)?
- [ ] Postfach für den Mailversand bei IONOS anlegen und mit „WP Mail SMTP“ verbinden (A-15) – bis dahin landen Mails der Website oft im Spam.

**Zugänge (Phase 0)**

- [ ] Hosting prüfen (4.1)
- [ ] DIVERA: API-Zugang in der gebuchten Stufe? Wie sind private und Jubiläumstermine markiert?
- [ ] Instagram auf professionelles Konto umstellen, Meta-Entwicklerkonto auf den Verein anlegen
- [ ] Joomla sichern, Umfang des Archivs festlegen (F-13)
- [x] Mail-Versand über den Hoster geprüft (05.12.2026: Test-Mail kommt im Posteingang an, ohne eigenes SMTP-Postfach); SPF/DKIM für eine Vereins-Absenderadresse beim Go-live prüfen (W-09)

**Inhalte**

- [ ] Kommandant (Impressum), Vorstandschaft mit allen Ämtern laut Satzung § 8 (F-08), Vertretung im Impressum (L-07), Jugendwart und Gruppenstunde
- [ ] Meilensteine der Chronik (Gründung 1902 und die Jubiläumstermine 2027 sind geklärt)
- [ ] Jubiläums-Schriftzug „125 Jahre“ als eigene Vektordatei; Vereinslogos mit in Pfade umgewandelter Schrift (die neuen SVGs nutzen die Schrift „Capture it“ als Text)
- [x] Offizielles Rot #C50E1F, dazu Gelb #EEE544 und Grau #4B4B4D (05.12.2026)
- [ ] Schriften der Flyer: Namen und Lizenz für die Website; Einsatz des Vereins-Gelbs
- [ ] Historisches Foto „Festzug“ (Save-the-Date): Urheber und Erlaubnis zur Veröffentlichung klären (L-06)
- [ ] Liste der Ortsteile und häufigen Nachbargemeinden für Einsatzberichte (D-09)
- [ ] Name für „Verantwortlich nach § 18 Abs. 2 MStV“ im Impressum
- [ ] Fahrzeugtypen und Funkrufnamen; Namen der Fotografinnen und Fotografen; Herkunft des Fotos vom 11/1
- [ ] Fotos und Texte vom Vereinsleben (Dorffest, Steckerlfisch, Atemschutz)
- [ ] Förderbeitrag und beide PDFs
- [ ] Kurztexte zu den Partnerfeuerwehren
- [ ] Tipp-Kalender durch den Kommandanten freigeben
- [ ] Notfallkontakte (Handbuch 11.3) und technische Ansprechperson für Schnittstellen (A-12)

**Recht**

- [ ] Verträge zur Auftragsverarbeitung mit Hoster und DIVERA
- [ ] Verzeichnis der Verarbeitungstätigkeiten
- [ ] Foto-Einwilligung in die Aufnahmeformulare
- [ ] Prüfung durch eine Fachperson für Datenschutz oder Recht vor dem Go-live

**Lernen**

- [ ] Verantwortlicher und Rechtsgrundlage für Lernergebnisse (Verein oder Markt, L-15) – Fachperson Datenschutz, ggf. Markt Ergolding
- [ ] Löschfrist (Annahme 3 Jahre), Mail am Monatsersten und Erinnerung zur Monatsmitte (E-13, E-24) bestätigen
- [ ] „Angemeldet bleiben“ bis 90 Tage für die Rolle Mitglied (E-25) und anonyme Teilnahmezahl (E-21) bestätigen
- [x] Löschen: Kommandanten und Admins dürfen alle Inhalte löschen, immer 30 Tage wiederherstellbar (09.12.2026, B-16)
- [ ] Wer zählt zum aktiven Feuerwehrdienst (E-10)? Sollen auch Jugendliche der Jugendfeuerwehr teilnehmen? Dann Einwilligung der Eltern klären
- [ ] Themenplan für 12 Monate und fachliche Prüfung der drei Beispielthemen durch den Kommandanten
- [ ] Datenschutzhinweis um „Lernen“ ergänzen (L-15). Dabei prüfen, ob Lernergebnisse unter die Mitgliederdaten der Satzung fallen (§ 16 Abs. 3 nennt „Untersuchungen und Prüfungen“) oder eine eigene Grundlage brauchen.
- [ ] Optional: Erlaubnis der Feuerwehrschulen, Grafiken aus Merkblättern zu übernehmen (L-14)

## 6. Umsetzungsplan

**Stand 04.12.2026:**

| Ergebnis | Stand |
| --- | --- |
| Übergangsseite | Fertig zum Hochladen |
| Demo v17 + Testsuite (738 + 68 Prüfungen) | Fertig, auf GitHub Pages |
| Handbuch | Version 1.20 fertig |
| Lastenheft | Version 1.39 |
| Backup-Paket | Wird mit jeder Version aktualisiert |

**Sofort:** Übergangsseite hochladen. Vorher Joomla komplett sichern und die Speicherdauer der Logfiles in datenschutz.html eintragen.

Jede Phase endet mit einer Abnahme durch den Verein. Claude Code arbeitet in einem eigenen Branch je Phase und öffnet einen Pull Request mit der Liste der erfüllten IDs.

1. **Phase 0 – Klärung und Zugänge** (Verein): offene Punkte aus Abschnitt 5, Hosting, GitHub-Organisation des Vereins, Staging-Subdomain.
2. **Phase 1 – Grundgerüst:**
   - WordPress mit 2FA, Backup, Protokoll und SMTP
   - Rollen samt „Mitglied“ und Einladungen (B-01 bis B-08, E-01, E-10), Verlauf und Spam-Schutz (B-07, B-20, N-05)
   - Tests und automatisches Hochladen auf die Testseite (Staging)
   - Abnahme: Jede Rolle kann genau das, was in der Tabelle steht; eine Wiederherstellung ist getestet.
3. **Phase 2 – Theme und Mitgliederbereich:**
   - Alle Seiten aus 2.1
   - Beiträge mit Fotos, Bearbeiten, Ausblenden und Löschen (B-09 bis B-11, B-14 bis B-16)
   - Inhalte-Übersicht, Editor, Rückgängig, Seiten pflegen (B-17 bis B-21), Einsatz von Hand (D-09)
   - Schnittstellen nach A-10 mit Diagnose und Notbetrieb (A-11), Anleitung (A-12)
   - Fotoverwaltung (B-12)
   - Handbuch-Link (B-13)
   - System-Bereich (A-01, A-03)
   - Bürgerinfos (C-04, C-07)
   - Abnahme: Design freigegeben, Demo-Tests übertragen und grün.
4. **Phase 3 – Inhalte und Schulung:**
   - Die Redaktion pflegt die Seiten selbst ein.
   - Redaktionsplan für 6 Monate
   - Archiv übernehmen
   - Handbuch mit Bildschirmfotos der echten Seite aktualisieren (A-06)
5. **Phase 4 – DIVERA und Freigabe** (D-, W-): Abnahme, wenn ein Testalarm in 15 Minuten einen korrekten, datensparsamen Entwurf erzeugt.
6. **Phase 5 – Instagram** (I-): Abnahme, wenn der Testpost und die Vorschau funktionieren.
7. **Phase 6 – Lernen** (E-): Themen in Schritten, Test, eigener Lernstand, Themenplan und Lernstand für Kommandanten. Abnahme: Laientest nach E-28, ein Admin sieht keine Ergebnisse, L-15 ist geklärt.
8. **Phase 7 – Go-live:**
   - Rechtstexte final
   - Überwachung und Monatsbericht (M-)
   - Barrierefreiheitsprüfung
   - Schulungsabend
   - Umzug auf www.feuerwehr-piflas.de nach A-13 (Sicherung und Bereinigung nach B-24/B-25)
   - Abnahme: Laientest (A-09), Übergabe-Übung (A-08), zwei Wochen ohne kritische Fehler
9. **Phase 8 – Ausbau (optional):** Facebook, Suche, amtliche Warnungen.

## 7. Vorlagen für Claude Code

Ins Repository gehören diese Vorlage als `CLAUDE.md`, das Lastenheft als `docs/lastenheft.md`, die Demo mit beiden Testsuiten und `ABDECKUNG.md` nach `docs/referenz-demo/`, die Arbeitspakete (`start/ARBEITSPAKETE.md`) nach `docs/start/` und das Handbuch nach `docs/handbuch/`.

```markdown
# Website Feuerwehr Piflas e.V. (WordPress)

## Projekt
Nur eigener Code:
- wp-content/themes/ff-piflas/           Block-Theme
- wp-content/plugins/ff-piflas-connect/  Rollen, Einladungen, DIVERA, Freigabe,
                                         Fotos, Instagram, Lernen, System-Bereich
Anforderungen: docs/lastenheft.md (IDs F-, D-, W-, I-, B-, M-, C-, S-, R-, J-,
E-, A-, N-, L-). Vorlage: docs/referenz-demo/ (Abnahme: test_app.py und
test_security.py; welche ID wie geprüft wird: ABDECKUNG.md).
Arbeitspakete: docs/start/ARBEITSPAKETE.md. Handbuch: docs/handbuch/ (A-06).

## Regeln
- Oberfläche, Commits und Handbuch auf Deutsch in Du-Form, alle gleichermaßen angesprochen
  gleichermaßen ansprechen, neutrale Formen zuerst (N-13); Code englisch.
- WordPress Coding Standards, PHP >= 8.2, kein Page-Builder.
- Inhalte in die Datenbank, nie ins Repo. Alles Veränderliche als
  Einstellung im Backend (A-01).
- Rollen (Admin, Kommandant, Redaktion, Mitglied)
  nur in src/Roles.php, DIVERA-Daten nur über src/Divera/Anonymizer.php,
  jeweils mit Tests.
- Jede schreibende Aktion: Nonce prüfen und current_user_can() mit eigener
  Capability – auch wenn die Oberfläche den Knopf nicht zeigt (B-03, N-05).
- Formulare idempotent: doppelt abgeschickt erzeugt nichts doppelt (B-20).
- Login: Drosselung nach 5 Fehlversuchen inkl. 2FA, Meldungen verraten nie,
  ob es ein Konto gibt (B-01, B-05). Austritt = deaktivieren (B-08).
- Schnittstellen nur in src/Divera/ und src/Instagram/ (Client, Mapping,
  Contract, README) mit Vertragstests gegen tests/fixtures/ (A-10 bis A-12).
  Bei jeder Änderung docs/betrieb/schnittstellen.md mitpflegen.
- Jede Änderung an Inhalten über den Verlauf-Dienst (B-07), nur anhängen.
- Veröffentlichen nur mit Pflicht-Bestätigung, serverseitig geprüft (W-04).
- Löschen durch Kommandanten und Admins, nach Nachfrage, über den Papierkorb (30 Tage, B-16).
- Fotos: verkleinern, EXIF/GPS auch im Original entfernen (B-11).
- Lernergebnisse nur in src/Learning/, eigene Tabelle, lesen nur mit der
  Rechteprüfung „Lernstand sehen“ (nur Kommandant), Löschfrist per Cron (E-09, E-11).
- Zugangsdaten nur in wp-config.php.
- Ausgaben immer escapen (esc_html, esc_attr, esc_url, wp_kses_post), Eingaben
  prüfen, Höchstlänge an jedem Textfeld (N-05, B-20). Externe Links nur https://.
- Keine externen Requests im Frontend; externe Links mit rel="noopener".
- Fremd-Plugins nur nach Rücksprache (docs/plugins.md).
- Jede neue Funktion: Handbuch-Abschnitt in einfacher Sprache.
- Demo-Prüfungen (test_app.py, test_security.py) als Playwright-Tests gegen die
  Testseite übertragen; jede ID aus ABDECKUNG.md braucht einen Test oder eine
  Abnahme.
- Neue Funktionen bekommen einen Schalter im System-Bereich, wenn sie von einer
  Klärung abhängen (DIVERA, Instagram, Lernen).
- Je Arbeitspaket ein Branch und ein PR mit Checkliste der erfüllten IDs.

## Entwicklung
npx @wordpress/env start | composer test | composer lint | npm run build
```

**Start-Prompt für Phase 1**

```text
Lies CLAUDE.md, docs/lastenheft.md, docs/start/ARBEITSPAKETE.md und
docs/referenz-demo/ (Demo, Tests, ABDECKUNG.md). Setze Arbeitspaket 1 um:
wp-env, Plugin ff-piflas-connect mit den vier Rollen aus 2.5 und je einer
Capability pro Aktion, Einladungen per E-Mail (7 Tage, erneut senden,
zurückziehen), keine Selbstregistrierung, Login-Drosselung, Austritt
(B-01 bis B-08, E-01, E-10, N-05), PHPUnit-Tests je Rolle, PHPCS mit
WordPress-Sicherheitsregeln und eine GitHub Action, die auf die Testseite
deployt. Stelle vorher deinen Plan, offene Fragen und die geplanten
Fremd-Plugins vor. Am Ende: PR mit Checkliste der IDs.
```

## 8. Änderungsverlauf

| Version | Datum | Änderungen |
| --- | --- | --- |
| 0.1–0.2 | 22.11.2026 | Erste Fassungen; Umstieg auf WordPress; Monitoring, Bürgerinfos, Fördermitglieder, Redaktionsplan, Jubiläum, Recht, Wartbarkeit |
| 1.0 | 22.11.2026 | An Demo v5 angeglichen: Partnerseite, Menügruppen, Du-Form, Fotos, Fotoverwaltung, Betriebsvarianten |
| 1.1 | 23.11.2026 | Bürgertipp nach Jahreszeit und Sonderhinweis (C-04), Warntag und Probealarm (C-07), Instagram als professionelles Konto |
| 1.2 | 23.11.2026 | Handbuch aufgenommen (B-13, A-06), Mitmach-Anfragen mit Spamschutz (F-06), Entwicklung auf VM (4.1), Dokumentenübersicht (4.2), offene Punkte nach Themen; IDs neu geordnet. |
| 1.3 | 23.11.2026 | Neu N-13 (Frauen und Männer gleichermaßen ansprechen); Rollen und Menügruppe „Ratgeber“ umbenannt. Handbuch 1.1, 401 Prüfungen. |
| 1.4 | 23.11.2026 | Neu B-14 bis B-16 (bearbeiten, ausblenden, löschen mit 30 Tagen Papierkorb). Handbuch 1.2, 424 Prüfungen. |
| 1.5 | 23.11.2026 | Ausnahmen von N-13 (Kommandant, Admin, FwDV-Funktionen); Rollen heißen Admin und Kommandant. Handbuch 1.3. |
| 1.6 | 23.11.2026 | Gesamtprüfung; präzisiert W-01, N-02, N-03, N-05, N-11 und Rollentabelle. Handbuch 1.4, 430 Prüfungen. |
| 1.7 | 23.11.2026 | Neu D-09, W-08, B-17 bis B-21, A-10 bis A-12 (Einsatz von Hand, Änderungen freigeben, Rückgängig, Inhalte-Übersicht, Editor, Höchstlängen, Seiten pflegen, robuste Schnittstellen); Verlauf (B-07) wird Muss; eine Rolle je Konto (B-01). Demo v6, 539 Prüfungen, Handbuch 1.5. |
| 1.8 | 23.11.2026 | Neu W-09 (E-Mail an die Kommandanten; in 1.9 auf einen Hinweis mit Link reduziert); alle Rollen legen Fahrzeuge und Geräte an (B-21). Demo v7, 565 Prüfungen, Handbuch 1.6. |
| 1.9 | 23.11.2026 | W-09 nur noch Hinweis mit Link (Verschwiegenheit); Freigabe und Verlauf als Vergleich (W-08, B-07); überörtliche Einsätze (D-02, D-09, L-03). Demo v8, 568 Prüfungen, Handbuch 1.7. |
| 1.10 | 23.11.2026 | B-17: letzte Aktion bleibt 5 Minuten oben sichtbar. Demo v9, 573 Prüfungen, Handbuch 1.8. |
| 1.11 | 23.11.2026 | Neu 2.12 Lernen (E-01 bis E-14) mit Rolle „Mitglied“ und L-14 bis L-17; Redaktionsplan unter „Inhalte“ (B-06, R-01). Demo v10, 643 Prüfungen, Handbuch 1.9. |
| 1.12 | 23.11.2026 | Neu B-22 (Zähler an den Bereichen); E-06 (5 Fragen, bestanden ab 4); B-02 (Admins ändern Rollen). Demo v11, 655 Prüfungen, Handbuch 1.10. |
| 1.13 | 23.11.2026 | Neu 2.13 Lernen gern und leicht (E-15 bis E-28) mit Themenplan für Kommandanten. Demo v12, 686 Prüfungen, Handbuch 1.11. |
| 1.14 | 23.11.2026 | B-10: nach dem Speichern in der Ansicht bleiben; neu B-23: öffentliche Seiten angemeldet mit Kopf und Leiste. Demo v13, 693 Prüfungen, Handbuch 1.12. |
| 1.15 | 23.11.2026 | Aufgeräumt, ohne neue Anforderungen: Doppelungen in 2.12 und 2.13 entfernt (E-02, E-05, E-06, E-07, E-13, E-14, E-24; Widerspruch 44/56 px aufgelöst), A-06 gekürzt, offene Punkte „Lernen“ gebündelt, Änderungsverlauf gekürzt. Demo ohne ungenutzten Code. Demo v14, Testsuite (693 Prüfungen), Handbuch 1.13. |
| 1.16 | 23.11.2026 | F-11: kein Notruf-Button im Kopf, „Login für Mitglieder“ ganz oben im Menü, Menü klarer gegliedert. Neu E-29: Bilder und Skizzen je Abschnitt mit Bildbeschreibung; fünf eigene Beispielskizzen. Geändert: E-02. Demo v15, Testsuite (738 Prüfungen), Handbuch 1.14. |
| 1.17 | 23.11.2026 | F-11: Menü-Knopf heißt nur „Login“, hell statt rot und senkrecht mittig; Gruppen-Überschriften grau, Rot nur für die aktuelle Seite. Demo v16 (ganze Website optisch überarbeitet), 700 Prüfungen, Handbuch 1.16. |
| 1.18 | 23.11.2026 | E-17: „Los geht’s“ auf der Karte führt direkt zur ersten Seite, kein doppeltes „Los geht’s“; Überblick zählt nicht als Schritt. F-11: Login-Knopf dunkelgrau. Demo v16, 700 Prüfungen, Handbuch 1.17. |
| 1.19 | 23.11.2026 | Prüfung der Testabdeckung, Sicherheits- und Ausfalltests. Präzisiert: B-05 (Sperre nach 5 Fehlversuchen, Passwort-Link), B-08 (Austritt), B-20 (keine Doppel-Einträge), N-05 (Rechte je Aktion, nur https-Links), N-11 (test_security.py, ABDECKUNG.md), F-04 (Vormerken je Termin). Demo v17, 700 + 68 Prüfungen, Handbuch 1.18. |
| 1.20 | 23.11.2026 | F-11, F-12, B-23: Auf der Website heißt es überall „Anmelden“ statt „Login“ (Menü, Kopf, Fußzeile, Anmeldeseite); Texte in B-01, B-02, B-13, E-15, E-25 angeglichen. Demo v17, 700 + 68 Prüfungen, Handbuch 1.19. |
| 1.21 | 27.11.2026 | Satzung eingearbeitet: 2.8 „keine Spenden online“ ist eine Festlegung des Projekts, keine Vorgabe der Satzung (§ 12), L-10 angepasst; Satzungsregeln für Fördermitglieder (§§ 3, 4, 6); neu S-04 (Beitritt nur schriftlich per PDF); F-08 Ämter der Vorstandschaft laut § 8; L-07 Vertretung im Impressum laut § 9 Abs. 2; offene Punkte zu Vereinsname, Pflege der Vereinsseite und Lernergebnissen (§ 16). Demo: Beispieltermine relativ zum heutigen Datum; Testsuite mit fester Uhr (23.11.2026), damit sie an jedem Tag gleich läuft. Demo v17, 703 + 68 Prüfungen, Handbuch 1.19. |
| 1.22 | 04.12.2026 | Jubiläum (2.10): echte Termine laut Save-the-Date (Fischgrillen 21.03., Piflaser-Kuppel-Cup 24.04., Piflaser Blaulichttag 13.06., Dorffest 12.09.2027), Gründung 1902 bestätigt; Übergangsseite kündigt die Termine an; rote Balken aus den Vereinsgrafiken in der Demo; offene Punkte zu Logo-Dateien, Rot, Schriften und historischem Foto. Demo v17, 705 + 68 Prüfungen, Handbuch 1.19. |
| 1.23 | 04.12.2026 | Neu N-14: Balken-Grafik der Corporate Identity unverändert für wichtige Buttons und Hervorhebungen, rechts als Parallelogramm verlängert, einheitliche Höhe, sonst einfaches Parallelogramm; N-08: alle Buttons als schräger Balken. Demo v17, 726 + 68 Prüfungen, Handbuch 1.20. |
| 1.24 | 04.12.2026 | F-01: Buttons der Bühne am Rechner nebeneinander unter Text und Foto, Überschrift ohne Worttrennung; F-11: „Anmelden“ am Rechner ganz rechts im Kopf. Demo v17, 732 + 68 Prüfungen, Handbuch 1.20. |
| 1.25 | 05.12.2026 | J-03: Flyer zum Festjahr auf der Jubiläumsseite; Mail-Versand geprüft; 2-Faktor mit dem Plugin „Two Factor“ (B-04, auf der Testseite eingerichtet); Website-Icon „FP“ (Corporate Design). Demo v17, 732 + 68 Prüfungen, Handbuch 1.20. |
| 1.26 | 05.12.2026 | N-14: zweite Form „Grafik rechts“ (um 180° gedreht), frei wählbar und automatisch bei Platzmangel, darf über den rechten Bildschirmrand laufen; einfaches Parallelogramm nur noch als Notlösung. Demo v17, 738 + 68 Prüfungen, Handbuch 1.20. |
| 1.27 | 05.12.2026 | N-08: Vereinsfarben Rot #C50E1F, Gelb #EEE544, Grau #4B4B4D; Website, Demo, Handbuch, Übergangsseite und Skizzen auf das Vereinsrot umgestellt; Jubiläum: Jahreszahlen weiß im Balken (N-14). Demo v17, 738 + 68 Prüfungen, Handbuch 1.20. |
| 1.28 | 05.12.2026 | N-14: Balken wechseln von oben nach unten ab (Fransen links, Fransen rechts …); bei Platzmangel laufen die Fransen links bzw. rechts über den Bildschirmrand, der Text bleibt ganz sichtbar; Stil „Balken rechts“ entfällt. Demo v17, 742 + 68 Prüfungen, Handbuch 1.20. |
| 1.29 | 05.12.2026 | Neu N-15: Anmeldeseite im Vereinsdesign (Foto vom Gerätehaus, Balken „Mitgliederbereich“ rot bis über den Rand, ohne Sprachauswahl); Website Theme 0.1.10 und Demo. Demo v17, 746 + 68 Prüfungen, Handbuch 1.20. |
| 1.30 | 08.12.2026 | Neu B-24: Platzhalter für leere Bereiche, Markierung „Beim offiziellen Start behalten“, Bereinigung vor dem Start; E-04: nur offizielle Fachbegriffe aus Feuerwehr und Rettungsdienst, Beispielthemen und Skizzen entsprechend überarbeitet. Demo v17, 746 + 68 Prüfungen, Handbuch 1.20. |
| 1.31 | 08.12.2026 | J-02: Jubiläum auf der Startseite als Band über die volle Breite (goldene Doppellinie, Jahreszahlen mit goldener Umrandung, jede Veranstaltung in einer Zeile, Countdown), „Alle Veranstaltungen“ darunter rechtsbündig. Demo v17, 748 + 68 Prüfungen, Handbuch 1.20. Startseite: Leerraum zwischen „Nächste Termine“ und „Letzte Einsätze“, gleiche Zeilenhöhe. |
| 1.32 | 08.12.2026 | F-01: Bühne nur noch mit „Mitmachen“ als Balken bis zum Bildschirmrand, „Fördermitglied werden“ entfällt dort. J-02/N-14: Balken „Alle Veranstaltungen“ mit Fransen links, rot durchgehend bis zum rechten Bildschirmrand wie auf der Anmeldeseite; solche Balken zählen beim Abwechseln nicht mit. Demo v17, 752 + 68 Prüfungen, Handbuch 1.20. |
| 1.33 | 08.12.2026 | N-14 neue Grundregel: alle roten Balken mit Fransen links, rot bis zum rechten Bildschirmrand, Text rechtsbündig mit dem übrigen Text der Seite (Rechner und Handy); das Abwechseln der Fransen-Seiten entfällt. Balken nur für Buttons (Jahreszahlen im goldenen Rahmen, Festjahr und „Neu im Fuhrpark“ als Etikett); alle Balken nach links gleich lang wie „Alle Veranstaltungen“. Demo v17, Handbuch 1.20. |
| 1.34 | 08.12.2026 | N-14: Balken „Mitgliederbereich“ auf der Anmeldeseite bleibt als einzige Ausnahme von „Balken nur für Buttons“ (Entscheidung Korbinian). Demo v17, 760 + 68 Prüfungen, Handbuch 1.20. |
| 1.35 | 08.12.2026 | N-14: „nach links gleich breit“ heißt: links vom Text immer genau die Grafik wie bei „Alle Veranstaltungen“, kein zusätzliches rotes Stück (z. B. bei „Mitmachen“). Demo v17, Handbuch 1.20. |
| 1.36 | 08.12.2026 | N-14: alle Balken reichen gleich weit nach links wie „Alle Veranstaltungen“ (Fransen auf einer Linie), dazwischen rot bis zum Text. Demo v17, Handbuch 1.20. |
| 1.37 | 08.12.2026 | N-14: Balken reichen etwa drei Viertel der Inhaltsbreite nach links (Fransen bei einem Viertel), Text direkt nach den Fransen, rot bis zum rechten Rand. J-02: Balken „Alle Veranstaltungen“ entfällt, stattdessen Link im Jubiläumsband. Demo v17, Handbuch 1.20. |
| 1.38 | 08.12.2026 | J-02: Veranstaltungen im Jubiläumsband sauber in zwei Spalten (Datum, Titel) und als Links zu je einem Beitrag in der Rubrik „125 Jahre“ (Beim offiziellen Start behalten). Demo v17, Handbuch 1.20. |
| 1.39 | 08.12.2026 | F-06/C-05: Formular „In 30 Sekunden melden“ auf der Website umgesetzt – Empfängeradresse unter Werkzeuge → Feuerwehr Piflas, Spamschutz (verstecktes Feld, Mindestzeit 3 Sekunden, 5 Anfragen pro Stunde je Anschluss), Auswahl Brandschutzerziehung. Demo v17, Handbuch 1.20. |
| 1.40 | 09.12.2026 | Neu E-30: Themen-Assistent in 7 Schritten (Schrittliste, Live-Vorschau, Vorlagen je Themenart, automatische Zwischensicherung, Tastenkürzel, Fragentyp Richtig/Falsch, Hinweise zur Fragenqualität, Übersicht der automatischen Auswertung); E-05 verweist darauf. Demo v18, Handbuch 1.21. |
| 1.41 | 09.12.2026 | N-14: In Formularkarten reicht der rote Balken nur etwa 24 px über den rechten Kartenrand hinaus. Demo v18, Handbuch 1.21. |
| 1.42 | 09.12.2026 | Neu E-31 (Übersicht „Lerninhalte“ mit Suche, Filtern und Werkzeugen) und E-32 (Versionen, Vergleich, Wiederherstellen, Änderungsentwurf für veröffentlichte Themen, Umgang mit geänderten Testfragen); E-05: jederzeit bearbeiten. Demo v19, Handbuch 1.22. |
| 1.43 | 09.12.2026 | Rolle „Bereichsredaktion“ entfällt (weniger Komplexität): vier Rollen Admin, Kommandant, Redaktion, Mitglied; auch Beiträge der Jugendfeuerwehr gehen über die Freigabe; bestehende Konten werden automatisch Redaktion (B-02, B-14, Rollentabelle, N-13). Demo v20, Handbuch 1.23. |
| 1.44 | 09.12.2026 | B-24: eigene Inhalte bleiben beim Löschen der Beispiele erhalten (mit Test); neu B-25 (Pflicht-Sicherung vor dem Löschen: Export der letzten 24 Stunden und bestätigtes Backup, serverseitig geprüft) und A-13 (Ablauf für den Umzug auf www mit Bestandsabgleich und Rückweg); Phase 7 verweist darauf. Demo v20 unverändert, Handbuch 1.24. |
| 1.45 | 09.12.2026 | Neu B-26: Einladungsmail im Design der Website mit Schritten zum Start und „Du kannst“ je Rolle (HTML mit Textfassung, eingebettete Bilder, kein Tracking); B-04/E-25: Mitglieder brauchen keine 2-Faktor-Anmeldung, für die Redaktion empfohlen. Demo v21, Handbuch 1.25. |
| 1.46 | 09.12.2026 | Rechte: Die Redaktion sieht und bearbeitet alle Beiträge (über die Freigabe), keine Einsatzberichte; Kommandanten zusätzlich alle Einsatzberichte (B-14, B-18, Rollentabelle). B-07: „Zuletzt geändert am … von …“ in der Übersicht, Schild „Von … geändert“ und Hinweis für Autorinnen und Autoren, wenn andere ihren Beitrag geändert haben. Demo v22, Handbuch 1.26. |
| 1.47 | 09.12.2026 | B-16: Löschen dürfen Kommandanten und Admins, für alle Inhalte; Gelöschtes ist immer 30 Tage lang wiederherstellbar – jetzt auch Lernthemen (Papierkorb, Ergebnisse erst mit dem endgültigen Löschen weg). Offener Punkt zum Löschen durch Kommandanten entschieden. Demo v23, Handbuch 1.27. |
| 1.48 | 09.12.2026 | Rolle heißt nur noch „Kommandant“; Kommandanten verwalten Mitglieder (B-01, B-02, B-08, Rollentabelle); die Rolle Admin wird nur im WordPress-Backend vergeben. „Zuletzt“ 30 Sekunden statt 5 Minuten (B-10, B-17). Neu N-15 (keine Popups). „Einsatz von Hand“ heißt „Neuer Einsatz“. Ausrüstung deaktiviert (B-21, F-05). Fotoverwaltung: „ganz entfernen, ohne Foto“ (B-12). Freigabe-Hinweis nennt keine Anzahl mehr. Demo v24, Handbuch 1.28. |
| 1.49 | 09.12.2026 | B-01: Benutzername = E-Mail-Adresse, automatisch (bestehende Konten ausgenommen). B-26: Absender „Feuerwehr Piflas“, großer Knopf „Anmelden“ als zentrales Element, Wasserzeichen im Kopfband wie im 112-Feld, Schritt 2 mit E-Mail-Adresse. Demo v25, Handbuch 1.29. |
| 1.50 | 09.12.2026 | E-10: Das Konto-Häkchen heißt „Aktiver Feuerwehrdienst“ statt „Einsatzabteilung“ – überall in Mitgliederverwaltung, Lernen, Lernstand, Mails, Handbuch und Demo. Demo v26, Handbuch 1.30. |
| 1.51 | 09.12.2026 | Neu B-27 (alle Mails im einheitlichen Design), B-28 (E-Mails verwalten und testen durch Admins) und E-33 (Erinnerungen an offene Lernthemen, verwaltet von den Kommandanten; Standard eine Mail am 1.; Karten mit Link direkt zum Thema). E-13, E-24, W-09 angepasst; Freigabe-Mail ohne Titel. Demo v27, Handbuch 1.31. |
| 1.52 | 10.12.2026 | Neu B-29 (Erscheint am: „Sofort veröffentlichen“ oder zu einem Termin, Datum vorbelegt mit heute; „Entwurf speichern“ zum gemeinsamen Vorbereiten) und B-30 (Hervorhebung auf der Startseite als Banner über die volle Breite über „Termine und Einsätze“, bis zu einem Datum). B-09, B-18, F-01 und R-03 angepasst. B-26: Kopfband der Mails unten gerade, Wasserzeichen bis an den Rand. Demo v28, Handbuch 1.32. |
| 1.53 | 10.12.2026 | B-29 ergänzt: „Zurück in den Entwurf“ für geplante und eingereichte Beiträge (wieder Entwurf ohne Termin), Entwurf ohne Termin, Hinweis bei geplanten Beiträgen nennt den Termin statt „sofort online“. Demo v29, Handbuch 1.33. |
| 1.54 | 10.12.2026 | B-18 und B-19 neu gefasst (Vorschlag A „Arbeitsliste“): Status-Reiter mit Anzahl, „Für dich“, Zeilen mit Titelbild und Status-Farbe, Aktionen über „⋯“ direkt unter der Zeile, „+ Beitrag“ unten rechts, am Rechner Liste und Editor nebeneinander mit Mehrfachauswahl; Editor in Abschnitten, Speichern-Leiste immer sichtbar, Eingaben auf dem Gerät gesichert, Vorschau. Demo v30, Handbuch 1.34. |
| 1.55 | 10.12.2026 | Neue Rolle Vorstand (Seiten pflegen, lernen; 2-Faktor Pflicht). Seiten (Verein, Chronik, Fahrzeuge) ändern nur Kommandanten, Vorstand und Admins direkt – die Redaktion schlägt keine Seiten-Änderungen mehr vor (B-21, W-08). Fotoverwaltung entfällt (B-12). B-02 neu gefasst (Benutzerverwaltung Variante B: Kennzahlen, Zu tun, Gruppen nach Rollen, Rolle am Konto ändern, am Rechner Spalten mit Ziehen, Einladen in drei Schritten). Demo v31, Handbuch 1.35. |
| 1.56 | 10.12.2026 | Neu: Rundmails für Vorstand, Kommandanten und Admins (B-31 bis B-33): eigene Mails im Design der Website mit Formatierung, Platzhaltern und Anhang (bis 10 MB), an alle Benutzer, aktiven Feuerwehrdienst oder einzelne Rollen plus zusätzliche Adressen, sofort, zu einem Termin oder jeden Monat; Vorlagen, Vorschau, Test an mich, Abmelde-Link. Rechtlicher Rahmen L-18. Vorstand mit Bereich „Rundmail“. Neu F-15: Fotos in Beitrag und Einsatzbericht nicht mehr im Vollformat, sondern Titelbild ganz und begrenzt, weitere als Kacheln, Großansicht beim Antippen. 2-Faktor-Anmeldung für den Vorstand nur noch empfohlen, Pflicht bleibt sie für Kommandanten und Admins (B-04). Demo v32, Handbuch 1.36. |
| 1.57 | 10.12.2026 | Vorname und Nachname getrennt (neu B-34): zwei Felder beim Einladen, Anzeige „Vorname Nachname“, Sortierung nach Nachname, „Name ändern“ am Konto für Kommandanten und Admins, Anrede in Mails mit dem Vornamen; bestehende Konten werden einmalig aufgeteilt. B-01 und B-02 angepasst. Rundmail: Formatierung als übliche Werkzeugleiste direkt am Textfeld (B-31). Demo v33, Handbuch 1.37. |
| 1.58 | 10.12.2026 | Neu B-35: Termine im Mitgliederbereich pflegen – anlegen, bearbeiten, löschen und wiederherstellen, am Handy zuerst gedacht; Kommandanten und Admins unter „Inhalte“ (Chip „Termine“), der Vorstand mit eigenem Bereich „Termine“. DIVERA-Termine bleiben nur lesbar. F-04 und Rollentabelle angepasst. Demo v34, Handbuch 1.38. |
| 1.59 | 10.12.2026 | F-15 neu gefasst (Wunsch des Kommandanten: „wie auf Instagram“): Foto-Bühne mit Fortschrittsbalken, Logo, Datum, Kategorie und Titel im Bild; am Handy randlos 4:5 zum Wischen, am Rechner 16:9 mit Pfeilen; Fotos, die nicht zur Bühne passen, ganz mit unscharfem Rand aus demselben Foto; Vorschaubilder neben bzw. unter dem Text; Antippen öffnet eine Slideshow, die nur von Hand weiterblättert. Ersetzt Titelbild mit Kacheln aus 1.56. Demo v35, Handbuch 1.39. |
| 1.60 | 10.12.2026 | B-06 und B-23 neu gefasst: Angemeldete sehen im Mitgliederbereich und auf der Website denselben Kopf wie die öffentliche Seite – zweizeiliges Logo, Name (Vorname/Nachname, Rolle), Menü, „Abmelden“ statt „Anmelden“, Handbuch in Knopfhöhe; unter 1.100 px Logo und ☰, im Menü oben „Abmelden“, Handbuch und Name. Der dunkle Streifen über der Website für Angemeldete entfällt. Demo v36, Handbuch 1.40. |
| 1.61 | 11.12.2026 | F-11 neu (Menü-Variante A, flach): Aktuelles, Einsätze, Termine und Bürgerinfos direkt im Kopf, nur „Über uns“ klappt auf (mit Jugendfeuerwehr); „Mitmachen“ als einziger roter Knopf, „Anmelden“ dezent; kein „Start“ mehr; „125 Jahre“ als roter Streifen über dem Kopf bis Ende 2027; unter 1.100 px ☰ mit „Mitmachen“ oben und „Anmelden für Mitglieder“ unten. F-01: „Fördermitglied werden“ über die Seite „Mitmachen“. Demo v37, Handbuch 1.41. |
| 1.62 | 11.12.2026 | D-07 entfällt: keine Einsatzzahlen und keine Jahresstatistik auf der Einsatzseite – größere Lagen mit vielen Einsätzen (z. B. Unwetter) stehen oft als ein Bericht, die Zahl würde dann nicht stimmen. F-03 angepasst. Demo v38. |
| 1.63 | 11.12.2026 | Neu B-36 „Nachwuchs“: im Bereich „Mitglieder“ sehen Admins, Kommandanten und Vorstand, wie viele Leute über die Website mitmachen wollen (Zeitraum, Gesamtzahl, Kachel je Interesse mit Vorjahr, Anfragen je Monat, Woher). F-06: jede gültige Anfrage wird anonym gezählt (Monat, Interesse, Formular). Der Vorstand hat statt „Rundmail“ den Bereich „Mitglieder“ mit Nachwuchs und Rundmails, ohne Konten (B-31, Rollentabelle). Demo v39, Handbuch 1.42. N-13: „alle“ statt „Frauen und Männer“ – auf „Mitmachen“ steht „Bei uns sind alle willkommen.“ Handbuch 2.1: Übersicht, welche Rolle was macht und sieht. |
| 1.64 | 11.12.2026 | Neu B-37: eigener Bereich „Einsätze“ für Kommandanten und Admins – Einsatzberichte anlegen, verwalten und die automatisch aus DIVERA erzeugten Berichte unter „Zu prüfen“ freigeben; die Einsätze wandern aus „Inhalte“ und aus der „Freigabe“ dorthin. Neu B-38: „Inhalte“ mit dem Umschalter Beiträge · Termine · Seiten; kein eigener Bereich „Seiten“ mehr, der Vorstand hat „Inhalte“ statt „Termine“ und „Seiten“. Neu N-16: einheitliche Bedienung aller Bereiche. Angepasst: W-01, W-02, B-06, B-18, B-21, B-22, B-35, Rollentabelle. Demo v40, Handbuch 1.43. |
| 1.65 | 11.12.2026 | B-26/B-27: Kopfband aller Mails mit dem großen zweizeiligen Logo links, ohne den Zusatz „Mitgliederbereich“. Demo v41. |
| 1.66 | 11.12.2026 | Neu A-14: Postausgang im System-Bereich – alle Mails der letzten 30 Tage mit Zeit, Art, Empfänger, Betreff und Status, Filter „Fehlgeschlagen“; ohne Inhalt, Mitmach-Anfragen ohne Namen. Demo v42, Handbuch 1.44. |
| 1.67 | 11.12.2026 | Neu A-15: Mails über ein Postfach des Vereins bei IONOS (SMTP mit DKIM und SPF) mit dem Plugin „WP Mail SMTP“ – Einladungen landeten sonst im Spam; Ampel-Punkt „E-Mail-Versand“, Anleitung. Demo v43, Handbuch 1.45. |
| 1.68 | 11.12.2026 | Neu B-39: Ersteinrichtung und Passwort verlässlich für Laien – Einladungslink 7 Tage und beliebig oft nutzbar, auch auf anderen Geräten; „Passwort vergessen“ schickt Eingeladenen die Einladung erneut, sonst einen Link (24 Stunden, mehrfach nutzbar, kein Ungültigmachen durch neue Anforderung); leeres Passwortfeld, mindestens 8 Zeichen, nach dem Festlegen sofort angemeldet; klare Hinweise auf der Anmeldeseite. B-26: Einladungsmail – Knopf, „Der Link gilt 7 Tage, bis [Datum]“, Textlink „Hier tippen: Passwort festlegen und Anmelden“, dann „So geht’s beim ersten Mal“ mit Schritten je Rolle (Kommandant und Admin mit 2-Faktor-Einrichtung, auch nur am Handy; Apple „Passwörter“). Passwort: mindestens 8 Zeichen, Groß- und Kleinbuchstaben, ein Sonderzeichen, beim Tippen abgehakt. 2-Faktor-Einrichtung auf Deutsch mit „Schlüssel kopieren“. Absender noreply@ statt wordpress@. Neu B-40: Konto endgültig löschen (nur Admins, WordPress-Backend). B-01, B-05 angepasst. Demo v44, Handbuch 1.46. |
| 1.69 | 11.12.2026 | B-26: Die Einladung enthält nur Links zur Erstanmeldung (Knopf und Textlink) – kein Handbuch-Link und keine Web-Adresse im Text, die Mail-Programme selbst verlinken („später oben über „Anmelden““ statt Adresse). B-06: im Kopf „Handbuch“ (Symbol mit Wort) links von „Abmelden“, „Abmelden“ ganz rechts an der Stelle von „Anmelden“. Einladung im Mitgliederbereich: Ablauf in Tagen mit Datum statt Stunden. Demo v45. |
| 1.70 | 11.12.2026 | A-15: bis das Postfach per SMTP läuft, Zustellbarkeit verbessern – Absender noreply@ der Hauptdomain (nicht neu.), Rücklaufadresse = Absender, „Antworten an“ die einladende Person, persönlicher Betreff „Einladung von [Name] zum Mitgliederbereich der Feuerwehr Piflas“, Knopf als Text (HTML) statt Bild. B-26 angepasst. B-06: „Handbuch“ im Kopf in gleicher Schrift und auf gleicher Schriftlinie wie die übrigen Menüpunkte, kleines Buchsymbol direkt am Wort. Demo v46. |
| 1.71 | 11.12.2026 | B-02: Bereich „Mitglieder“ platzsparend – Kennzahlen als Chips, „Zu tun“ zusammengefasst, Konten als kompakte Zeilen mit „⋯“ (Name ändern, Rolle, Verlauf), Admins und Ausgetreten zugeklappt; feste Reihenfolge. B-36: Nachwuchs ganz unten und zugeklappt. B-39: Passwortfelder verdeckt mit „Passwort anzeigen“ für beide, am Handy ohne automatische Großschreibung. Demo v47, Handbuch 1.47. |
