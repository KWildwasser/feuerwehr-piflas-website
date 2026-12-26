# Testabdeckung: Lastenheft-IDs → Prüfungen

Stand 26.12.2026 · Lastenheft 1.135 · Demo v73 · `test_app.py` (1148 Prüfungen) und `test_security.py` (80 Prüfungen)

So lesen: „Demo“ nennt, wo die Referenz-Demo die Anforderung prüft (Testname oder Bereich der Testsuite). „Echte Website“ sagt, wie sie in WordPress zusätzlich geprüft wird. „–“ heißt: in der Demo nicht prüfbar (Server, Mail, Menschen, Verträge). Diese Liste ist die Abnahmeliste für Claude Code: Jede Zeile braucht vor dem Go-live einen grünen Test oder eine abgehakte Abnahme.

| ID | Prio | Anforderung | Demo | Echte Website |
| --- | --- | --- | --- | --- |
| A-01 | Muss | Alles Veränderliche wird im Backend gepflegt, ohne Programmieren: Seit… | Bereich „System“ | Abnahme von Hand bzw. Checkliste (Phase 7) |
| A-02 | Muss | Geschütztes Design: Die Redaktion arbeitet mit Bausteinen. Layout, Far… | – (Sperre gibt es nur im WordPress-Theme) | Redaktion versucht Farben oder Layout zu ändern – gesperrt |
| A-03 | Muss | Zustands-Ampel im System-Bereich für Erreichbarkeit, Updates, Backup, … | Bereich „System“ | Abnahme von Hand bzw. Checkliste (Phase 7) |
| A-04 | Muss | Automatische Updates und Backups, das Zertifikat erneuert sich selbst.… | – | Auto-Update und Backup im Monatsbericht sichtbar |
| A-05 | Muss | WordPress-Standard und wenige bekannte, kostenlose Plugins statt Eigen… | – | Plugin-Liste in docs/plugins.md prüfen |
| A-06 | Muss | Das Handbuch (PDF, bebildert, Du-Form) ist Teil der Lieferung. Es erkl… | „Handbuch: für eingeloggte Benutzer im Kopf verlinkt“ | Abnahme von Hand bzw. Checkliste (Phase 7) |
| A-07 | Muss | Konten und Verträge laufen auf den Verein (Domain, Hosting, DIVERA, Me… | – | Checkliste: Verträge und Tresor |
| A-08 | Muss | Immer mindestens zwei Admins. Jährlich eine Übergabe-Übung mit Test de… | 3× direkt, z. B. „B-02/A-08: Admin-Konten lassen sich im Mitgliederbereic“ | Übergabe-Übung mit Wiederherstellung |
| A-09 | Muss | Laientest als Abnahme: Ein Mitglied ohne IT-Kenntnisse erledigt zehn t… | – | Laientest mit drei Mitgliedern (Phase 7) |
| A-10 | Muss | Schnittstellen austauschbar gebaut: Je Schnittstelle (DIVERA, Instagra… | 1× direkt, z. B. „A-10: DIV-FMT – bei geänderter Antwort wird nichts über“ | Abnahme von Hand bzw. Checkliste (Phase 7) |
| A-11 | Muss | Diagnose und Notbetrieb im System-Bereich: je Schnittstelle Status, Fe… | 2× direkt, z. B. „D-08/A-11: beide Schnittstellen gestört – alle öffentli“ | Abnahme von Hand bzw. Checkliste (Phase 7) |
| A-12 | Muss | Reparatur-Anleitung „Schnittstellen reparieren“ (docs/betrieb/schnitts… | Bereich „Schnittstellen“ | Reparatur-Probe nach der Anleitung (unter 2 Stunden) |
| A-13 | Muss | Umzug auf www.feuerwehr-piflas.de (Go-live): Die Testseite wird zur ec… | – | Abnahme von Hand bzw. Checkliste (Phase 7) |
| A-14 | Muss | Postausgang im System-Bereich (nur Admins, Lastenheft 1.66): alle Mail… | 2× direkt, z. B. „A-14: Filter „Fehlgeschlagen“ zeigt nur fehlgeschlagene“ | Abnahme von Hand bzw. Checkliste (Phase 7) |
| A-15 | Muss | Zuverlässige Zustellung (Lastenheft 1.67): Alle Mails der Website gehe… | 2× direkt, z. B. „Wartbarkeit: Zustands-Ampel mit 7 Punkten (A-15: E-Mail“ | Abnahme von Hand bzw. Checkliste (Phase 7) |
| A-16 | Muss | Schnittstellen getrennt (#416): Zwischen DIVERA und Instagram (und jed… | – (nur WordPress: tests/schnittstellen_trennung.py) | Abnahme von Hand bzw. Checkliste (Phase 7) |
| B-01 | Muss | Konten nur per Einladung durch einen Admin oder Kommandanten (Vorname,… | 2× direkt, z. B. „Login: keine Rollenauswahl – die Rolle steht im Konto (“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-02 | Muss | Benutzerverwaltung (Bereich „Mitglieder“, Admins und Kommandanten), am… | 21× direkt, z. B. „B-02 (1.74): Enter in Schritt 1 führt zu Schritt 2 stat“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-03 | Muss | Die Rechte sind laut Rollentabelle fest im eigenen Plugin hinterlegt. … | 4× direkt, z. B. „B-03: ohne Anmeldung kein Zugriff auf #r (weiter zum Lo“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-04 | Muss | 2-Faktor-Anmeldung ist Pflicht für Admins, Kommandanten und für alle K… | 2× direkt, z. B. „B-02/B-04 (1.56): Wechsel in den Vorstand – keine Pflic“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-05 | Muss | „Passwort vergessen“ per Mail (B-39): Der Link gilt 24 Stunden und läs… | 5× direkt, z. B. „B-44: nach 5 Fehlversuchen 15 Minuten Pause (wie B-05)“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-06 |  | Der Mitgliederbereich ist voll am Handy bedienbar. Die untere Leiste z… | 5× direkt, z. B. „B-06/B-23 (1.60): Menü am Handy – oben „Abmelden“, daru“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-07 | Muss | Verlauf: Jeder Beitrag, Einsatzbericht, jedes Fahrzeug und Gerät und d… | 4× direkt, z. B. „B-07: Liste zeigt „Zuletzt geändert … von …“ und Schild“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-08 | Muss | Bei Austritt deaktiviert ein Admin oder Kommandant das Konto nach Nach… | 6× direkt, z. B. „B-08: Deaktivieren fragt nach und sagt, dass Beiträge b“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-09 | Muss | Ein Beitrag besteht aus Titel, Kategorie (Verein, Übung, Jugendfeuerwe… | 1× direkt, z. B. „B-09 (1.80): Vorstand reicht einen Beitrag zur Freigabe“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-10 | Muss | Nach dem Speichern oder Veröffentlichen bleibt man angemeldet in der b… | 4× direkt, z. B. „B-10: nach dem Veröffentlichen bleibt man in „Inhalte“,“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-11 | Muss | Fotos (alle Rollen): mehrere aus Kamera oder Galerie, vor dem Absenden… | Bereich „Beiträge und Fotos“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-12 |  | Entfällt (Lastenheft 1.55): keine eigene Seite „Fotos“ mehr. Fotos wer… | 2× direkt, z. B. „B-12 (1.55): kein Link mehr auf eine Seite „Fotos““ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-13 | Muss | Handbuch: Das PDF „Handbuch Mitgliederbereich“ ist nur für angemeldete… | Bereich „System“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-14 | Muss | Bearbeiten im Editor (B-19): Beiträge (Titel, Kategorie, Text, Fotos, … | Bereich „Bearbeiten, Ausblenden, Löschen“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-15 | Muss | Ausblenden: Mit denselben Rechten wie bei B-14, aber ohne Freigabe, lä… | Bereich „Bearbeiten, Ausblenden, Löschen“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-16 | Muss | Löschen: Kommandanten und Admins, für alle Inhalte (Beiträge, Einsatzb… | 7× direkt, z. B. „B-35/B-16: Löschen fragt an der Stelle nach“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-17 | Muss | Rückgängig: Nach jeder Änderung (speichern, ausblenden, löschen, entfe… | 9× direkt, z. B. „B-35/B-17: Rückgängig nimmt das Wiederherstellen zurück“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-18 | Muss | Übersicht „Inhalte“ als Arbeitsliste, am Handy zuerst gedacht und ausg… | 11× direkt, z. B. „B-37/B-18: Einsätze – über 300 Einsatzberichte, seitenw“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-19 | Muss | Editor: Ein Eintrag öffnet sich auf einer eigenen Seite (am Rechner re… | 12× direkt, z. B. „B-19: „Termin ändern“ springt direkt zur Veröffentlichu“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-20 | Muss | Grenzen gegen Missbrauch: Höchstlängen für alle Textfelder ohne Ausnah… | 1× direkt, z. B. „B-20: jedes Textfeld hat eine Höchstlänge“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-21 | Muss | Seiten pflegen (in „Inhalte“ unter „Seiten“, B-38; nur Kommandanten, V… | 3× direkt, z. B. „B-21 (1.55): Redaktion kommt nicht in „Seiten““ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-22 |  | Zähler an den Bereichen: Ist etwas zu tun, zeigt das Symbol in der unt… | 5× direkt, z. B. „B-22/B-37: Zahl an „Einsätze“ zeigt zu prüfende Bericht“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-23 |  | Angemeldet bleiben auf der öffentlichen Seite: Wer angemeldet ist, sie… | 2× direkt, z. B. „B-23 (1.60): auf der öffentlichen Seite angemeldet blei“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-24 | Muss | Testphase und offizieller Start: Leere Bereiche werden mit Platzhalter… | – | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-25 | Muss | Sicherung vor dem Löschen: Das Löschen nach B-24 geht erst, wenn (1) e… | – | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-26 | Muss | Einladungsmail im Design der Website (B-01): Absender „Feuerwehr Pifla… | 4× direkt, z. B. „B-26/B-39 (1.68): Einladungsmail – Knopf, gültig bis Da“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-27 | Muss | Einheitliche E-Mails: Alle Mails der Website – Einladung (B-26), Lerne… | 2× direkt, z. B. „B-27/B-31 (1.65): Kopfband mit großem zweizeiligem Logo“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-28 | Muss | E-Mails verwalten (Admins, Bereich „System“ → „E-Mails“): jede Mail-Ar… | 3× direkt, z. B. „B-28: Karte „E-Mails“ mit allen zehn Mail-Arten (1.109:“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-29 | Muss | Geplant veröffentlichen und gemeinsam vorbereiten: Jeder Beitrag hat „… | 18× direkt, z. B. „B-29: „Sofort veröffentlichen“ ist Standard, dazu „Entw“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-30 | Muss | Hervorhebung auf der Startseite: Mit dem Häkchen „Auf der Startseite h… | 8× direkt, z. B. „B-30: Häkchen zeigt „Hervorheben bis“, 14 Tage vorbeleg“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-31 | Muss | Rundmails (Vorstand, Kommandanten, Admins): eigene E-Mails im Design d… | 13× direkt, z. B. „B-31: Chip „Geplant“ zeigt Termin und Wiederholung“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-32 | Muss | Empfänger und Versand der Rundmail: „An wen?“ – „Alle Benutzer“ (Stand… | 12× direkt, z. B. „B-31/B-32 (1.102): Inhalt, Empfänger, Versand und Vorsc“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-33 | Muss | Rundmail technisch: Versand über den Mail-Versand des Hosters (Kapitel… | 1× direkt, z. B. „B-33: verschickte Rundmail nur ansehen, als neue verwen“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-34 | Muss | Vorname und Nachname: Jedes Konto hat Vorname und Nachname als getrenn… | 7× direkt, z. B. „B-34: ohne Nachname geht es nicht weiter, der Fokus spr“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-35 | Muss | Termine pflegen (Kommandanten, Vorstand, Admins), am Handy zuerst geda… | 18× direkt, z. B. „B-35: Chip „Termine“ in „Inhalte““ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-36 | Muss | Mitmach-Anfragen (Admins, Kommandanten, Vorstand; bis Lastenheft 1.72 … | 7× direkt, z. B. „B-36 (1.73): „Mitmach-Anfragen“ ganz unten zugeklappt, “ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-37 | Muss | Reiter Inhalte › Einsätze (Kommandanten; Admins nur zum Ansehen; Laste… | 6× direkt, z. B. „B-37/B-18: Einsätze – über 300 Einsatzberichte, seitenw“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-38 | Muss | „Inhalte“ bündelt alles, was auf der Website steht (Lastenheft 1.64): … | 2× direkt, z. B. „B-38: „Seiten“ liegt unter „Inhalte“ (Leiste bleibt auf“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-39 | Muss | Ersteinrichtung und Passwort – verlässlich auch ohne IT-Erfahrung (Las… | 2× direkt, z. B. „B-26/B-39 (1.68): Einladungsmail – Knopf, gültig bis Da“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-40 | Muss | Konto endgültig löschen (Lastenheft 1.68, nur Admins, im WordPress-Bac… | – | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-41 | Muss | Eigene Seite „2-Faktor-Anmeldung einrichten“ im Mitgliederbereich (Las… | 10× direkt, z. B. „B-41: eigene Seite – Wahl Passkey oder Authenticator-Ap“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-42 | Muss | E-Mail-Adresse eines Kontos ändern (Lastenheft 1.73, Admins und Komman… | 6× direkt, z. B. „B-42/N-15: „E-Mail ändern“ klappt am Konto auf, kein Po“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-43 | Muss | Feedback-Knopf (nur Testphase, Lastenheft 1.76 – vor dem Umzug A-13 en… | 8× direkt, z. B. „B-43: ohne Anmeldung kein Feedback-Knopf“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-44 | Muss | Seite „Mein Konto“ im Mitgliederbereich (Lastenheft 1.78, alle Rollen)… | 26× direkt, z. B. „B-44: am Handy steht im Menü unter dem Namen „Mein Kont“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-45 |  | Bildausschnitt beim Foto-Upload (Lastenheft 1.82, freier Rahmen seit 1… | 17× direkt, z. B. „B-45: Ausschnitt-Feld ist zu, solange niemand eines öff“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-46 | Muss | Bearbeiten direkt im Beitrag (Lastenheft 1.85, Rückmeldung #10): Wer a… | 1× direkt, z. B. „B-46 (1.85/N-17): im Beitrag Pille „✎ Bearbeiten“ für a“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-47 |  | Startübersicht „Home“ (Lastenheft 1.92, #31, Kommandant und Admin): De… | 3× direkt, z. B. „B-47 (1.92): Kommandant – „Heute“ statt „Freigabe“, kei“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-48 | Muss | „Was ist neu?“ (Lastenheft 1.97, geändert 1.99 #67, alle angemeldeten … | – | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-49 | Muss | System-Bereich aufgeräumt (Lastenheft 1.108, #65, nur Admins; Funktion… | – | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-50 | Muss | Mitmach-Anfragen bearbeiten (Lastenheft 1.109, #62; Freigabe Eigentüme… | 11× direkt, z. B. „B-50/B-47: Kachel „offene Mitmach-Anfragen“ vorn mit ro“ | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-51 | Muss | Handy-Editor in drei Schritten (Lastenheft 1.111, #71; Freigabe Eigent… | – (nur WordPress: Handy-Editor, tests/handyeditor.py) | Playwright tests/handyeditor.py (Handy 390 px mit Touch und Rechner): Schritte, Ausschnitt, Pinch, Sortieren, automatisch sichern, Arbeitsstand |
| B-52 | Muss | Merkmal „Jugendwart“ (Lastenheft 1.112, #72): Keine eigene Rolle, sond… | – | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-53 | Muss | Jugend ohne eigenen Bereich (#508, Mockup freigegeben 25.12.2026; erse… | – | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-54 | Muss | Liste importieren (Lastenheft 1.124, #175, Konzept und Mockup freigege… | – | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-56 | Muss | Anmelden mit Passkey ohne Passwort (Lastenheft 1.120, #102; Plugin „Se… | – | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-57 | Muss | Redaktions-Assistent (KI) (Lastenheft 1.126, #289): Ein KI-Assistent d… | – | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-58 | Soll | Merkmal „KI-Assistent“ (Lastenheft 1.128, #364): Zusatz zu jeder Rolle… | – | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-59 | Soll | Beitrag mit KI vorbereiten (#364): Wer das Merkmal hat, sieht in „Inha… | – | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-60 | Soll | Datenschutz und Sicherheit der KI-Entwürfe (#364): Fotos werden neu ko… | – | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| B-61 | Muss | Fragen & Antworten (#468). Im Kürzel-Menü steht direkt unter „Mein Kon… | – | PHPUnit je Rolle: Capabilities, Nonces, Escaping; Playwright: Ablauf |
| C-01 | Muss | Notruf richtig absetzen (W-Fragen), Verhalten bis zum Eintreffen der F… | Bereich „Inhalte (`test_security.py`)“ | Playwright: Inhalte; jährliche Prüfung durch den Kommandanten |
| C-02 | Muss | Gewarnt sein: Warn-Apps wie NINA, Bedeutung der drei Sirenensignale mi… | 1× direkt, z. B. „C-02: Warn-App, Sirenensignale, Pegel-Link“ | Playwright: Inhalte; jährliche Prüfung durch den Kommandanten |
| C-03 | Muss | Rauchwarnmelderpflicht und Brandschutz im Haushalt (in Bayern Pflicht … | 1× direkt, z. B. „C-03: Rauchwarnmelderpflicht“ | Playwright: Inhalte; jährliche Prüfung durch den Kommandanten |
| C-04 | Muss | Der Bürgertipp auf der Startseite wechselt automatisch nach Datum aus … | Bereich „Bürgerinfos“ | Playwright: Inhalte; jährliche Prüfung durch den Kommandanten |
| C-05 | Soll | Brandschutzerziehung für Kitas und Schulen, Anfrage über das Formular … | – (Soll) | Playwright: Inhalte; jährliche Prüfung durch den Kommandanten |
| C-06 | Kann | Amtliche Warnungen für Ergolding, vom Server abgerufen, ohne Einbettun… | – (Kann) | Playwright: Inhalte; jährliche Prüfung durch den Kommandanten |
| C-07 | Muss | Die Termine (2. Donnerstag im März: Probealarm Bayern; 2. Donnerstag i… | Bereich „Bürgerinfos“ | Playwright: Inhalte; jährliche Prüfung durch den Kommandanten |
| D-01 | Muss | Neue Alarme werden alle 5 Minuten abgerufen (WP-Cron und zusätzlich ei… | Bereich „Freigabe und DIVERA“ | PHPUnit: Vertragstests mit anonymisierten Beispielantworten, Anonymisierer, Cron-Lauf |
| D-02 | Muss | Übernommen werden nur Datum, Uhrzeit (auf die Viertelstunde gerundet),… | 1× direkt, z. B. „Einsatz von Hand: Straße oder Hausnummer im Einsatzort “ | PHPUnit: Vertragstests mit anonymisierten Beispielantworten, Anonymisierer, Cron-Lauf |
| D-03 | Muss | Zuordnung DIVERA-Stichwort → öffentliche Einsatzart mit Symbol, im Mit… | Bereich „Freigabe und DIVERA“ | PHPUnit: Vertragstests mit anonymisierten Beispielantworten, Anonymisierer, Cron-Lauf |
| D-04 | Muss | Veröffentlichung frühestens 2 Stunden nach dem Alarm (einstellbar), au… | Bereich „Einsatz von Hand“ | PHPUnit: Vertragstests mit anonymisierten Beispielantworten, Anonymisierer, Cron-Lauf |
| D-05 | Muss | Ist das Modul DIVERA-Termine an, erscheinen alle nicht privaten Termin… | 1× direkt, z. B. „B-35/D-05: Termine aus DIVERA sind gekennzeichnet und n“ | PHPUnit: Vertragstests mit anonymisierten Beispielantworten, Anonymisierer, Cron-Lauf |
| D-06 | Muss | Der Zugangsschlüssel liegt nur auf dem Server. Es sind zwei Schlüssel … | Bereich „Freigabe und DIVERA“ | Code-Suche: Schlüssel nur in wp-config.php; Diagnosebericht ohne Schlüssel |
| D-07 |  | Entfällt (Lastenheft 1.62): keine Einsatzzahlen und keine Jahresstatis… | 1× direkt, z. B. „D-07 entfällt: keine Einsatzzahlen auf der Einsatzseite“ | PHPUnit: Vertragstests mit anonymisierten Beispielantworten, Anonymisierer, Cron-Lauf |
| D-08 | Muss | Fällt DIVERA aus, läuft die Website normal weiter. Der Fehler erschein… | 3× direkt, z. B. „D-08/A-11: beide Schnittstellen gestört – alle öffentli“ | PHPUnit: Vertragstests mit anonymisierten Beispielantworten, Anonymisierer, Cron-Lauf |
| D-09 | Muss | Einsatz von Hand: Nur Kommandanten legen Einsätze ohne DIVERA an (z. B… | Bereich „Einsatz von Hand“ | PHPUnit: Vertragstests mit anonymisierten Beispielantworten, Anonymisierer, Cron-Lauf |
| D-10 | Muss | Termine und Einsätze aus DIVERA sind zwei eigenständige Module (K-04);… | Bereich „Freigabe und DIVERA“ | PHPUnit: Vertragstests mit anonymisierten Beispielantworten, Anonymisierer, Cron-Lauf |
| D-11 | Muss | Mitglieder-Abgleich mit DIVERA (Admins und Kommandanten, eigenes Modul… | Bereich „Freigabe und DIVERA“ | PHPUnit: Vertragstests mit anonymisierten Beispielantworten, Anonymisierer, Cron-Lauf |
| E-01 | Muss | Rolle „Mitglied“: nur lesen und lernen. Die untere Leiste zeigt nur „L… | 2× direkt, z. B. „E-01: Mitglied hat keinen Zugriff auf #r (keine Schreib“ | PHPUnit: Rechteprüfung „Lernstand sehen“, Löschfrist per Cron; Playwright: Ablauf |
| E-02 | Muss | Ein Thema besteht aus Titel, Monat, Symbol, Einleitung, Abschnitten (Ü… | 1× direkt, z. B. „E-02: „Das Wichtigste“ als eigene Seite“ | PHPUnit: Rechteprüfung „Lernstand sehen“, Löschfrist per Cron; Playwright: Ablauf |
| E-03 | Muss | Ein Thema je Monat. Am Monatsersten wird das geplante Thema automatisc… | 7× direkt, z. B. „E-03: Thema des Monats steht oben, Status „offen““ | PHPUnit: Rechteprüfung „Lernstand sehen“, Löschfrist per Cron; Playwright: Ablauf |
| E-04 | Muss | Material der Staatlichen Feuerwehrschulen Bayern (Feuerwehr-Lernbar, M… | 8× direkt, z. B. „E-04: Lernbar nur als Link, kein Einbetten“ | PHPUnit: Rechteprüfung „Lernstand sehen“, Löschfrist per Cron; Playwright: Ablauf |
| E-05 | Muss | Themen anlegen, jederzeit bearbeiten (auch nach der Veröffentlichung, … | 8× direkt, z. B. „E-05: Entwürfe und Verwaltung für Mitglieder unsichtbar“ | PHPUnit: Rechteprüfung „Lernstand sehen“, Löschfrist per Cron; Playwright: Ablauf |
| E-06 | Muss | Test: genau 5 Fragen mit je 2 bis 4 Antworten, genau eine richtig, jed… | 6× direkt, z. B. „E-06: ohne Antwort keine Auswertung“ | PHPUnit: Rechteprüfung „Lernstand sehen“, Löschfrist per Cron; Playwright: Ablauf |
| E-07 | Muss | Eigener Lernstand: Jede Person sieht nur ihre eigenen Ergebnisse – je … | 5× direkt, z. B. „E-07: Mitglied sieht den eigenen Lernstand“ | PHPUnit: Rechteprüfung „Lernstand sehen“, Löschfrist per Cron; Playwright: Ablauf |
| E-08 | Muss | Lernstand (nur Kommandanten): je Thema Teilnahme (x von y, in %), Zahl… | 5× direkt, z. B. „E-08/E-09: Lernstand mit Datenschutz-Hinweis“ | PHPUnit: Rechteprüfung „Lernstand sehen“, Löschfrist per Cron; Playwright: Ablauf |
| E-09 | Muss | Sichtbarkeit: Einzelergebnisse sehen nur die Person selbst und die Kom… | 4× direkt, z. B. „E-09: Mitglied sieht keine Ergebnisse oder Namen andere“ | PHPUnit: Rechteprüfung „Lernstand sehen“, Löschfrist per Cron; Playwright: Ablauf |
| E-10 | Muss | Wer zählt: alle Konten mit dem Häkchen „Aktiver Feuerwehrdienst“. Der … | 2× direkt, z. B. „E-10: Konten außerhalb des aktiven Feuerwehrdienstes ge“ | PHPUnit: Rechteprüfung „Lernstand sehen“, Löschfrist per Cron; Playwright: Ablauf |
| E-11 | Muss | Datensparsam: gespeichert werden nur Konto, Thema, Zeitpunkt, gegebene… | 2× direkt, z. B. „E-11/E-12: Hinweis zu Freiwilligkeit, Sichtbarkeit, Lös“ | PHPUnit: Rechteprüfung „Lernstand sehen“, Löschfrist per Cron; Playwright: Ablauf |
| E-12 | Muss | Hinweise: Auf „Lernen“ ein aufklappbarer Hinweis „Wer sieht meine Erge… | 3× direkt, z. B. „E-11/E-12: Hinweis zu Freiwilligkeit, Sichtbarkeit, Lös“ | PHPUnit: Rechteprüfung „Lernstand sehen“, Löschfrist per Cron; Playwright: Ablauf |
| E-13 | Soll | E-Mail zum neuen Thema nach dem Erinnerungsplan (E-33, Standard: am Mo… | – (Mail) | PHPUnit: Rechteprüfung „Lernstand sehen“, Löschfrist per Cron; Playwright: Ablauf |
| E-14 | Muss | Barrierefrei nach N-02: Tastatur und Vorlesesoftware, ab 360 px ohne s… | Bereich „Lernen“ | PHPUnit: Rechteprüfung „Lernstand sehen“, Löschfrist per Cron; Playwright: Ablauf |
| E-15 | Muss | Messbare Ziele: vom Anmelden bis zum ersten Lerninhalt höchstens 2 Tip… | Bereich „Gern und leicht lernen“ | PHPUnit: Rechteprüfung „Lernstand sehen“, Löschfrist per Cron; Playwright: Ablauf |
| E-16 | Muss | Startseite „Lernen“ ohne Scrollen (Rechner 1280 × 800, Handy 390 × 844… | 3× direkt, z. B. „E-16: persönliche Begrüßung, Dauer des Themas genannt“ | PHPUnit: Rechteprüfung „Lernstand sehen“, Löschfrist per Cron; Playwright: Ablauf |
| E-17 | Muss | Lernen in Schritten: je Abschnitt eine Seite, dann „Das Wichtigste“ mi… | 7× direkt, z. B. „E-16/E-17: „Los geht’s“ auf der Karte führt direkt zur “ | PHPUnit: Rechteprüfung „Lernstand sehen“, Löschfrist per Cron; Playwright: Ablauf |
| E-18 | Muss | Test: eine Frage pro Bildschirm mit großen Antwortflächen. Nach „Antwo… | 3× direkt, z. B. „E-18: eine Frage pro Bildschirm“ | PHPUnit: Rechteprüfung „Lernstand sehen“, Löschfrist per Cron; Playwright: Ablauf |
| E-19 | Muss | Ergebnis: „Geschafft!“ mit kurzer Erfolgs-Animation (entfällt bei der … | 4× direkt, z. B. „E-06/E-19: 3 von 5 – nicht bestanden, ermutigend formul“ | PHPUnit: Rechteprüfung „Lernstand sehen“, Löschfrist per Cron; Playwright: Ablauf |
| E-20 | Muss | Persönlicher Fortschritt kompakt: „x / y Themen“ mit Balken und „n Mon… | 3× direkt, z. B. „E-20: Serie „2 Monate in Folge“ nur für die Person selb“ | PHPUnit: Rechteprüfung „Lernstand sehen“, Löschfrist per Cron; Playwright: Ablauf |
| E-21 | Soll | Gemeinsames Ziel: „x von y aus dem aktiven Feuerwehrdienst haben es ge… | 1× direkt, z. B. „E-21: gemeinsames Ziel als anonyme Zahl“ | PHPUnit: Rechteprüfung „Lernstand sehen“, Löschfrist per Cron; Playwright: Ablauf |
| E-22 | Muss | Nachholen: offene frühere Themen als Zeilen „Zum Nachholen“ mit Symbol… | Bereich „Gern und leicht lernen“ | PHPUnit: Rechteprüfung „Lernstand sehen“, Löschfrist per Cron; Playwright: Ablauf |
| E-23 | Muss | Jedes Thema hat ein Symbol mit Farbe (Auswahl: Verkehr, Erste Hilfe, G… | 2× direkt, z. B. „E-16/E-23: Thema des Monats als große Karte mit Symbol,“ | PHPUnit: Rechteprüfung „Lernstand sehen“, Löschfrist per Cron; Playwright: Ablauf |
| E-24 | Soll | Erinnern ohne zu nerven: Erinnerungen nur nach dem Plan der Kommandant… | Bereich „Gern und leicht lernen“ | PHPUnit: Rechteprüfung „Lernstand sehen“, Löschfrist per Cron; Playwright: Ablauf |
| E-25 | Soll | Leichter Zugang: Der Link in der Mail führt nach dem Anmelden direkt z… | 2× direkt, z. B. „E-25 (1.106): „Auf diesem Gerät angemeldet bleiben“ vor“ | PHPUnit: Rechteprüfung „Lernstand sehen“, Löschfrist per Cron; Playwright: Ablauf |
| E-26 | Muss | Themenplan für Kommandanten und Admins: 12 Monate auf einen Blick (2 z… | 6× direkt, z. B. „E-05/E-26 (1.94): Admin plant Themen im Themenplan, ohn“ | PHPUnit: Rechteprüfung „Lernstand sehen“, Löschfrist per Cron; Playwright: Ablauf |
| E-27 | Muss | Hilfen beim Anlegen: Themenideen zum Antippen (setzen Titel und Symbol… | 4× direkt, z. B. „E-27: Themenideen zum Antippen“ | PHPUnit: Rechteprüfung „Lernstand sehen“, Löschfrist per Cron; Playwright: Ablauf |
| E-28 | Muss | Abnahme mit Laien (wie A-09): Drei Mitglieder ohne Einweisung schaffen… | – (Laientest) | Laientest mit drei Mitgliedern und einem Kommandanten |
| E-29 | Muss | Bilder und Skizzen: Je Abschnitt ein Bild, am besten eine einfache Ski… | 5× direkt, z. B. „E-29: Überblick zeigt die erste Skizze mit Bildbeschrei“ | PHPUnit: Rechteprüfung „Lernstand sehen“, Löschfrist per Cron; Playwright: Ablauf |
| E-30 | Muss | Themen-Assistent für Kommandanten und Admins: Anlegen und Bearbeiten i… | 18× direkt, z. B. „E-30: Assistent mit 7 Schritten, nur der aktuelle Schri“ | PHPUnit: Rechteprüfung „Lernstand sehen“, Löschfrist per Cron; Playwright: Ablauf |
| E-31 | Muss | Übersicht „Lerninhalte“ für Kommandanten und Admins: alle Themen an ei… | 8× direkt, z. B. „E-26/E-31: Abbrechen führt zurück zu den Lerninhalten“ | PHPUnit: Rechteprüfung „Lernstand sehen“, Löschfrist per Cron; Playwright: Ablauf |
| E-32 | Muss | Versionen und Bearbeitungshistorie: Jedes Speichern ergibt eine Versio… | 14× direkt, z. B. „E-32: Hinweis „veröffentlicht“ und Versionsnummer im Ed“ | PHPUnit: Rechteprüfung „Lernstand sehen“, Löschfrist per Cron; Playwright: Ablauf |
| E-33 | Muss | Erinnerungen an offene Lernthemen, verwaltet von den Kommandanten unte… | 5× direkt, z. B. „E-33: Standard ist eine Erinnerung am 1. des Monats“ | PHPUnit: Rechteprüfung „Lernstand sehen“, Löschfrist per Cron; Playwright: Ablauf |
| F-01 | Muss | Startseite: Von oben nach unten: (1) Bühne: Das Foto füllt die ganze B… | 4× direkt, z. B. „[1280] F-01/N-14: nur „Mitmachen“ unter Bild und Text, “ | Playwright gegen die Testseite (übertragene Demo-Prüfungen) |
| F-02 | Muss | Aktuelles: Beiträge als Liste mit Foto, filterbar nach Kategorie; zuer… | Bereich „Aktuelles und Einsätze“ | Playwright gegen die Testseite (übertragene Demo-Prüfungen) |
| F-03 | Muss | Einsätze: Liste der Einsätze der letzten 3 Monate (Lastenheft 1.103, #… | 2× direkt, z. B. „F-03 (1.103): nur die Einsätze der letzten 3 Monate, ke“ | Playwright gegen die Testseite (übertragene Demo-Prüfungen) |
| F-04 | Muss | Termine: Nicht-private DIVERA-Termine (D-05) und im Mitgliederbereich … | 2× direkt, z. B. „B-35/F-04: neuer Termin sofort auf der öffentlichen Sei“ | Playwright gegen die Testseite (übertragene Demo-Prüfungen) |
| F-05 | Muss | Fahrzeuge & Technik: Neuestes Fahrzeug hervorgehoben. Je Fahrzeug eine… | „Fahrzeugseite zeigt alle Fotos inkl. Wechsellader“ | Playwright gegen die Testseite (übertragene Demo-Prüfungen) |
| F-06 | Muss | Mitmachen: Formular ganz oben (Name, Telefon oder E-Mail, Interesse, D… | 5× direkt, z. B. „[vname] F-06 (1.100): Mitmachen – dunkles Band mit 3 We“ | Playwright gegen die Testseite (übertragene Demo-Prüfungen) |
| F-07 | Muss | Jugendfeuerwehr: Vorstellung, Gruppenstunde, Ansprechperson, Button „S… | 1× direkt, z. B. „F-07/L-11: Jugendfeuerwehr mit „Schnuppern“, Fotos nur “ | Playwright gegen die Testseite (übertragene Demo-Prüfungen) |
| F-08 | Muss | Verein & Chronik: Vorstandschaft, Mitgliedschaft und Chronik ab Gründu… | 1× direkt, z. B. „F-08: Vorstandschaft mit allen Ämtern laut Satzung § 8“ | Playwright gegen die Testseite (übertragene Demo-Prüfungen) |
| F-09 | Muss | Partnerfeuerwehren: Eigene Seite. Je Wehr (Ergolding, Oberglaim) eine … | Bereich „Navigation“ | Playwright gegen die Testseite (übertragene Demo-Prüfungen) |
| F-10 | Muss | Bürgerinfos, Fördermitglied, Impressum/Datenschutz: Siehe 2.7, 2.8 und… | „Recht/Impressum enthält …“, „Recht/Datenschutz enthält …“ | Playwright gegen die Testseite (übertragene Demo-Prüfungen) |
| F-11 | Muss | Navigation: Kopf mit Logo und Menü, ohne Notruf-Button (Notruf 112 ste… | 13× direkt, z. B. „[vname] F-11 (1.85): Kopf bleibt beim Scrollen oben, de“ | Playwright gegen die Testseite (übertragene Demo-Prüfungen) |
| F-12 | Muss | Fußzeile: Adresse, E-Mail, Telefon (nicht ständig besetzt), Impressum,… | 1× direkt, z. B. „F-12: Telefon mit Hinweis „nicht ständig besetzt““ | Playwright gegen die Testseite (übertragene Demo-Prüfungen) |
| F-13 | Soll | Archiv: Ausgewählte alte Einsatzberichte aus Joomla übernehmen, alte A… | – (Soll, Joomla-Umzug) | Playwright gegen die Testseite (übertragene Demo-Prüfungen) |
| F-14 | Kann | Suche: Volltextsuche. | – (Kann) | Playwright gegen die Testseite (übertragene Demo-Prüfungen) |
| F-15 | Muss | Fotos in Beitrag und Einsatzbericht (Foto-Bühne): Beiträge und Einsatz… | 10× direkt, z. B. „F-15 (1.59): Foto-Bühne mit Balken je Foto, Logo, Datum“ | Playwright gegen die Testseite (übertragene Demo-Prüfungen) |
| F-16 | Muss | Mitmach-Seiten: (Lastenheft 1.122, #245, #263; Freigabe Eigentümer 16.… | – | Playwright gegen die Testseite (übertragene Demo-Prüfungen) |
| F-17 | Soll | Rundgang: (#261, Freigabe Eigentümer 17.12.2026). Ganz unten auf jeder… | – | Playwright gegen die Testseite (übertragene Demo-Prüfungen) |
| F-18 | Soll | Beitrag teilen: (Lastenheft 1.128, #363, #381) Jeder öffentliche Beitr… | – | Playwright gegen die Testseite (übertragene Demo-Prüfungen) |
| G-01 | Muss | Ort und Navigation. Der Verleih ist ein Modul im Bereich „Verein“ (U-1… | – | PHPUnit: Rechte, Nonces, Verfügbarkeitsprüfung, Löschfrist per Cron; Playwright: Ablauf je Rolle und Bildbreite (Paket 1 bis 3) |
| G-02 | Muss | Rollen. Alle Rollen (auch Mitglied) sehen Bestand und Belegung und tra… | – | PHPUnit: Rechte, Nonces, Verfügbarkeitsprüfung, Löschfrist per Cron; Playwright: Ablauf je Rolle und Bildbreite (Paket 1 bis 3) |
| G-03 | Muss | Bestand. Je Gerät: Name, Foto (B-11), Inventarnummer (z. B. `V-014`, a… | – | PHPUnit: Rechte, Nonces, Verfügbarkeitsprüfung, Löschfrist per Cron; Playwright: Ablauf je Rolle und Bildbreite (Paket 1 bis 3) |
| G-04 | Muss | Ausleihe eintragen. Knopf „+ Ausleihe“: was und wie viele (mehrere Ger… | – | PHPUnit: Rechte, Nonces, Verfügbarkeitsprüfung, Löschfrist per Cron; Playwright: Ablauf je Rolle und Bildbreite (Paket 1 bis 3) |
| G-05 | Muss | Liste „Ausleihen“. Umschalter „Ausleihen · Bestand“, Reiter Kommend · … | – | PHPUnit: Rechte, Nonces, Verfügbarkeitsprüfung, Löschfrist per Cron; Playwright: Ablauf je Rolle und Bildbreite (Paket 1 bis 3) |
| G-06 | Muss | Ausgeben und zurückmelden. Beim Ausgeben: Menge, Zustand, optional Fot… | – | PHPUnit: Rechte, Nonces, Verfügbarkeitsprüfung, Löschfrist per Cron; Playwright: Ablauf je Rolle und Bildbreite (Paket 1 bis 3) |
| G-07 | Muss | Gerät und Belegung. Die Gerätekarte zeigt Foto, Nummer, Art, Kategorie… | – | PHPUnit: Rechte, Nonces, Verfügbarkeitsprüfung, Löschfrist per Cron; Playwright: Ablauf je Rolle und Bildbreite (Paket 1 bis 3) |
| G-08 | Muss | Verlauf und Rückgängig. Jede Änderung an Bestand und Ausleihen wird mi… | – | PHPUnit: Rechte, Nonces, Verfügbarkeitsprüfung, Löschfrist per Cron; Playwright: Ablauf je Rolle und Bildbreite (Paket 1 bis 3) |
| G-09 | Muss | Einstellungen (System › Module, Karte „Verleih“, nur Admin). Hauptscha… | – | PHPUnit: Rechte, Nonces, Verfügbarkeitsprüfung, Löschfrist per Cron; Playwright: Ablauf je Rolle und Bildbreite (Paket 1 bis 3) |
| G-10 | Muss | Home-Karten (U-05). „Heute abholen“, „Heute zurück“ und „Überfällig“ (… | – | PHPUnit: Rechte, Nonces, Verfügbarkeitsprüfung, Löschfrist per Cron; Playwright: Ablauf je Rolle und Bildbreite (Paket 1 bis 3) |
| G-11 | Soll | Erinnerungen und Mails (Paket 2). Mails im Design der Website (B-27): … | – | PHPUnit: Rechte, Nonces, Verfügbarkeitsprüfung, Löschfrist per Cron; Playwright: Ablauf je Rolle und Bildbreite (Paket 1 bis 3) |
| G-12 | Muss | Datensparsamkeit. Vom Ausleiher nur Name, Telefon (oder E-Mail) und Zw… | – | PHPUnit: Rechte, Nonces, Verfügbarkeitsprüfung, Löschfrist per Cron; Playwright: Ablauf je Rolle und Bildbreite (Paket 1 bis 3) |
| G-13 | Soll | Prüffristen (#220). Je Gerät optional „Nächste Prüfung am“ (z. B. DGUV… | – | PHPUnit: Rechte, Nonces, Verfügbarkeitsprüfung, Löschfrist per Cron; Playwright: Ablauf je Rolle und Bildbreite (Paket 1 bis 3) |
| G-14 | Muss | Bedienung. Am Handy zuerst gedacht (390 px), kein Popup (N-15), klare … | – | PHPUnit: Rechte, Nonces, Verfügbarkeitsprüfung, Löschfrist per Cron; Playwright: Ablauf je Rolle und Bildbreite (Paket 1 bis 3) |
| G-15 | Soll | Mails im Verleih (Paket 2, #219). Wer im Verleih einträgt, bekommt ein… | – | PHPUnit: Rechte, Nonces, Verfügbarkeitsprüfung, Löschfrist per Cron; Playwright: Ablauf je Rolle und Bildbreite (Paket 1 bis 3) |
| I-01 | Muss | Die Startseite zeigt die neuesten 6 Instagram-Beiträge als Kacheln (PC… | 1× direkt, z. B. „I-01/A-11: Instagram gestört – statt Vorschau nur ein L“ | PHPUnit: Vertragstests mit Beispielantworten; Testpost mit Meta-Testkonto |
| I-02 | Muss | Freigegebene Einsätze und Beiträge mit Häkchen werden als Bild- oder K… | „Instagram-Kachel erscheint“ | PHPUnit: Vertragstests mit Beispielantworten; Testpost mit Meta-Testkonto |
| I-03 | Muss | Die Bildunterschrift kommt aus einer Vorlage mit Text, „Link in Bio“ u… | – | PHPUnit: Vertragstests mit Beispielantworten; Testpost mit Meta-Testkonto |
| I-04 | Muss | Der Zugangsschlüssel (Token) erneuert sich automatisch. Bei Problemen … | „Wartbarkeit: Instagram mit einem Klick neu verbinden“ | PHPUnit: Vertragstests mit Beispielantworten; Testpost mit Meta-Testkonto |
| I-05 | Kann | Facebook-Crosspost. | – (Kann) | PHPUnit: Vertragstests mit Beispielantworten; Testpost mit Meta-Testkonto |
| J-01 | Muss | Im System-Bereich: Jubiläum an/aus und Enddatum (Standard: Ankündigung… | Bereich „Jubiläum“ | PHPUnit: Zeitsteuerung mit gesetztem Datum; Playwright |
| J-02 | Muss | Auf der Startseite ein Jubiläumsband über die volle Bildschirmbreite (… | 1× direkt, z. B. „Jubiläum: Band über die volle Breite, Jahreszahlen mit “ | PHPUnit: Zeitsteuerung mit gesetztem Datum; Playwright |
| J-03 | Muss | Eigene Seite mit dem Festjahr als Zeitleiste: Rückblick bei vergangene… | Bereich „Jubiläum“ | PHPUnit: Zeitsteuerung mit gesetztem Datum; Playwright |
| J-04 | Muss | Die Termine kommen aus DIVERA (Kategorie „Jubiläum“). | Bereich „Jubiläum“ | PHPUnit: Zeitsteuerung mit gesetztem Datum; Playwright |
| J-05 | Soll | Nach jedem Fest wird ein Rückblick-Entwurf angelegt. | Bereich „Jubiläum“ | PHPUnit: Zeitsteuerung mit gesetztem Datum; Playwright |
| J-06 | Muss | Nach dem Festjahr verschwinden Bereich, Menüpunkt und Hinweis automati… | Bereich „Jubiläum“ | PHPUnit: Zeitsteuerung mit gesetztem Datum; Playwright |
| J-07 | Soll | Aufruf zum Mithelfen und zur Fördermitgliedschaft, dazu ein Foto-Hinwe… | – (Soll) | PHPUnit: Zeitsteuerung mit gesetztem Datum; Playwright |
| K-01 | Muss | Vier Übernahme-Fälle. A: Die Pipeline läuft weiter – alles wie bisher.… | – | Playwright und PHP-Tests: Modulschalter, Notbetrieb (tests/modulschalter.py, tests/notbetrieb.py); Abnahme: Übergabe-Übung |
| K-02 | Muss | Fall D garantiert: Updates von WordPress-Kern und Fremd-Plugins laufen… | – | Playwright und PHP-Tests: Modulschalter, Notbetrieb (tests/modulschalter.py, tests/notbetrieb.py); Abnahme: Übergabe-Übung |
| K-03 | Muss | Kern: öffentliche Seiten, Beiträge, Termine, Einsätze, Mitmach-Anfrage… | – | Playwright und PHP-Tests: Modulschalter, Notbetrieb (tests/modulschalter.py, tests/notbetrieb.py); Abnahme: Übergabe-Übung |
| K-04 | Muss | Module: alles andere. Heute: Lernen, Rundmails, Jugend, Reichweite, Fe… | – | Playwright und PHP-Tests: Modulschalter, Notbetrieb (tests/modulschalter.py, tests/notbetrieb.py); Abnahme: Übergabe-Übung |
| K-05 | Muss | Ausstiegsweg je Modul: Daten exportieren (JSON mit allen Tabellen, CSV… | – | Playwright und PHP-Tests: Modulschalter, Notbetrieb (tests/modulschalter.py, tests/notbetrieb.py); Abnahme: Übergabe-Übung |
| K-06 | Muss | Ein ausgeschaltetes oder fehlerhaftes Modul beeinträchtigt nie den Ker… | – | Playwright und PHP-Tests: Modulschalter, Notbetrieb (tests/modulschalter.py, tests/notbetrieb.py); Abnahme: Übergabe-Übung |
| K-07 | Muss | Inhalte bleiben WordPress: Alles Öffentliche liegt als normale WordPre… | – | Playwright und PHP-Tests: Modulschalter, Notbetrieb (tests/modulschalter.py, tests/notbetrieb.py); Abnahme: Übergabe-Übung |
| K-08 | Muss | Notbetrieb ohne eigenes Plugin: Ist das Plugin aus, liefern Startseite… | – | Playwright und PHP-Tests: Modulschalter, Notbetrieb (tests/modulschalter.py, tests/notbetrieb.py); Abnahme: Übergabe-Übung |
| K-09 | Muss | Unabhängig von der VM: Die CI läuft auf dem eigenen Rechner (spart Git… | – | Playwright und PHP-Tests: Modulschalter, Notbetrieb (tests/modulschalter.py, tests/notbetrieb.py); Abnahme: Übergabe-Übung |
| K-10 | Soll | Technik und Betrieb auf einen Blick (#111, #226): Eine druckbare A4-Se… | – | Playwright und PHP-Tests: Modulschalter, Notbetrieb (tests/modulschalter.py, tests/notbetrieb.py); Abnahme: Übergabe-Übung |
| K-11 | Soll | Nutzung je Funktion anonym messen (#227, #449): Das System zählt je Mo… | – | Playwright und PHP-Tests: Modulschalter, Notbetrieb (tests/modulschalter.py, tests/notbetrieb.py); Abnahme: Übergabe-Übung |
| L-01 | Muss | Art. 4, 5 BayFwG: Verein betreibt, Kommandant gibt frei, schriftlich m… | „Recht/Impressum enthält …“ | Prüfung durch Fachperson bzw. Markt; technische Teile per Test |
| L-02 | Muss | Verschwiegenheit (Art. 20 GO, Merkblatt StMI): Keine vertraulichen Ein… | „E-Mail: nur Hinweis, keine Inhalte …“ | Prüfung durch Fachperson bzw. Markt; technische Teile per Test |
| L-03 | Muss | DSGVO / BayDSG: Keine erkennbaren Personen, Kennzeichen oder Objekte; … | Bereich „Recht“ | Prüfung durch Fachperson bzw. Markt; technische Teile per Test |
| L-04 | Muss | Pietät: Bei Verletzten oder Toten erst nach Information von Polizei un… | 1× direkt, z. B. „W-05/L-04: Warnhinweis bei technischer Hilfe“ | Prüfung durch Fachperson bzw. Markt; technische Teile per Test |
| L-05 | Muss | DSGVO Art. 6, 13, 21; KUG: Fotos von Festen und Übungen: vorher inform… | Bereich „Recht“ | Prüfung durch Fachperson bzw. Markt; technische Teile per Test |
| L-06 | Muss | Urheberrecht: Nur Fotos mit geklärten Rechten | Bereich „Recht“ | Prüfung durch Fachperson bzw. Markt; technische Teile per Test |
| L-07 | Muss | § 5 DDG, § 18 MStV; Satzung § 9 Abs. 2: Vollständiges Impressum. „Vert… | 1× direkt, z. B. „L-07: Impressum nennt die Vertretung laut Satzung § 9“ | Prüfung durch Fachperson bzw. Markt; technische Teile per Test |
| L-08 | Muss | DSGVO Art. 13, 26, 28: Datenschutzerklärung (Hosting, Formulare mit ge… | Bereich „Recht“ | Prüfung durch Fachperson bzw. Markt; technische Teile per Test |
| L-09 | Muss | TDDDG § 25: Keine Cookies beim Besuch, keine Drittanbieter | 1× direkt, z. B. „N-01/L-09: während aller Sicherheitstests keine Anfrage“ | Prüfung durch Fachperson bzw. Markt; technische Teile per Test |
| L-10 | Muss | Festlegung des Projekts (Satzung § 12 lässt Spenden zu), AO: Keine Spe… | 1× direkt, z. B. „L-10: keine Spendenannahme über die Website“ | Prüfung durch Fachperson bzw. Markt; technische Teile per Test |
| L-11 | Muss | Jugendschutz: Hinweis für unter 18-Jährige (bis 1.79: 16), Jugendfotos… | 1× direkt, z. B. „F-07/L-11: Jugendfeuerwehr mit „Schnuppern“, Fotos nur “ | Prüfung durch Fachperson bzw. Markt; technische Teile per Test |
| L-12 | Muss | BFSG / BayBITV: Vermutlich nicht verpflichtend; Ziel trotzdem WCAG 2.2… | Seitenrundgang „Barrierefreiheit-Basics“ | Prüfung durch Fachperson bzw. Markt; technische Teile per Test |
| L-13 | Muss | Haftung für Links: Externe Links erkennbar, Hinweis im Impressum | „Recht/Impressum: Hinweis zu externen Links“ | Prüfung durch Fachperson bzw. Markt; technische Teile per Test |
| L-14 | Muss | Urheberrecht (UrhG): Lehrmaterial der Feuerwehrschulen, der DGUV und a… | „E-04: Lernbar nur als Link“ | Prüfung durch Fachperson bzw. Markt; technische Teile per Test |
| L-15 | Muss | DSGVO Art. 5, 6, 13, 26/28; BayDSG: Lernergebnisse sind personenbezoge… | „E-11/E-12: Hinweis …“ | Prüfung durch Fachperson bzw. Markt; technische Teile per Test |
| L-16 | Muss | Ehrenamt, Persönlichkeitsrecht: Keine Leistungs- oder Verhaltenskontro… | „E-09: Mitglied sieht keine Ergebnisse oder Namen anderer“ | Prüfung durch Fachperson bzw. Markt; technische Teile per Test |
| L-17 | Muss | DGUV Vorschrift 49 (§ 8 Unterweisung), FwDV 2, BayFwG: Ausbildung und … | „E-12: Sicherheitshinweis“ | Prüfung durch Fachperson bzw. Markt; technische Teile per Test |
| L-18 | Muss | DSGVO Art. 6, 7, 21; UWG § 7: Rundmails an Benutzer gehören zur Verein… | – | Prüfung durch Fachperson bzw. Markt; technische Teile per Test |
| M-01 | Muss | Ein externer Dienst prüft die Startseite alle 5 Minuten. Bei Ausfall u… | – | Abnahme von Hand: Dienst einrichten, Ausfall simulieren, Mail prüfen |
| M-02 | Muss | Warnung auch bei Teilfehlern: DIVERA seit über 2 Stunden gestört, Back… | „Wartbarkeit: Zustands-Ampel mit 6 Punkten“ | Abnahme von Hand: Dienst einrichten, Ausfall simulieren, Mail prüfen |
| M-03 | Muss | Monatsbericht per Mail am 1. an Admins und Vorstand: Verfügbarkeit, Up… | – | Abnahme von Hand: Dienst einrichten, Ausfall simulieren, Mail prüfen |
| M-04 | Soll | Reichweite (Lastenheft 1.122, #192, #193; ersetzt „Entfällt“ aus 1.118… | „Recht/DSGVO: keine Anfragen an Dritte“ | Abnahme von Hand: Dienst einrichten, Ausfall simulieren, Mail prüfen |
| N-01 | Muss | Datenschutz Die Reichweiten-Zählung (M-04) setzt keine Cookies und spe… | 1× direkt, z. B. „N-01/L-09: während aller Sicherheitstests keine Anfrage“ | Lighthouse, axe, Security-Header-Scan, Playwright |
| N-02 | Muss | Barrierefreiheit | Bereich „Seitenrundgang in 360/390/430/1280 px“ | Lighthouse, axe, Security-Header-Scan, Playwright |
| N-03 | Muss | Mobile first | Bereich „Seitenrundgang in 360/390/430/1280 px“ | Lighthouse, axe, Security-Header-Scan, Playwright |
| N-04 | Muss | Performance Beim Laden springt nichts (Lastenheft 1.122, #230, #255, #… | – | Lighthouse mobil ≥ 90 |
| N-05 | Muss | Sicherheit Sicherheits-Header und Schnittstellen (Lastenheft 1.122, #1… | 12× direkt, z. B. „B-03/N-05: role – verbotene Aktionen ändern nichts, auc“ | Lighthouse, axe, Security-Header-Scan, Playwright |
| N-06 | Muss | Betrieb | – | Wiederherstellung auf der Testseite proben |
| N-07 | Muss | Kosten | – | Kostenaufstellung beim Go-live |
| N-08 | Muss | Design | 2× direkt, z. B. „[vname] N-08: Buttons als schräger Balken (balken-schra“ | Lighthouse, axe, Security-Header-Scan, Playwright |
| N-09 | Muss | Ansprache | Bereich „Ansprache“ | Lighthouse, axe, Security-Header-Scan, Playwright |
| N-10 | Muss | Bildrechte | Bereich „Inhalte (`test_security.py`)“ | Lighthouse, axe, Security-Header-Scan, Playwright |
| N-11 | Muss | Tests | Diese Liste | Lighthouse, axe, Security-Header-Scan, Playwright |
| N-12 | Muss | SEO Die Sitemap `/wp-sitemap.xml` ist technisch immer vorhanden (auch … | – | Sitemap und strukturierte Daten prüfen |
| N-13 | Muss | Alle ansprechen | 2× direkt, z. B. „Ansprache: N-13 – keine rein männlichen Formen, Ausnahm“ | Lighthouse, axe, Security-Header-Scan, Playwright |
| N-14 | Muss | Balken-Grafik Regeln für Knöpfe (Lastenheft 1.124, #223): Der große Ba… | 14× direkt, z. B. „[vname] N-17/N-14: #r – Fransenbalken unverändert“ | Lighthouse, axe, Security-Header-Scan, Playwright |
| N-15 | Muss | Anmeldeseite | 10× direkt, z. B. „[vname] N-15: Anmeldeseite mit Foto, Balken „Mitglieder“ | Lighthouse, axe, Security-Header-Scan, Playwright |
| N-16 | Muss | Einheitliche Bedienung | – | Lighthouse, axe, Security-Header-Scan, Playwright |
| N-17 | Muss | Ecken und Listen (Stil 6 „Dezent + Magazin“) | 7× direkt, z. B. „[vname] N-17: #r – alle Ecken höchstens 4 px (außer Kre“ | Lighthouse, axe, Security-Header-Scan, Playwright |
| N-18 | Muss | Updates ohne Zwischenzustand | – | Trockenlauf dev/deploy-probe.sh (WP-Repo, lokaler SFTP-Server) und Abrufe während jedes Hochladens in der CI |
| N-19 | Muss | Übergabefähigkeit | – | Lighthouse, axe, Security-Header-Scan, Playwright |
| R-01 | Muss | Plan im Mitgliederbereich mit Thema, Datum, zuständiger Person und Sta… | „Thema einplanen“ | PHPUnit: Zeitsteuerung und Erinnerungen per Cron; Playwright |
| R-02 | Soll | Feste Formate und Jahresanlässe (Hauptversammlung, Dorffest, Steckerlf… | – (Soll) | PHPUnit: Zeitsteuerung und Erinnerungen per Cron; Playwright |
| R-03 | Muss | Beiträge zeitgesteuert veröffentlichen (B-29), auch auf Instagram. | „Einsatz von Hand: 2-Stunden-Regel …“ (gleiche Zeitsteuerung) | PHPUnit: Zeitsteuerung und Erinnerungen per Cron; Playwright |
| R-04 | Muss | Erinnerung an die zuständige Person 3 Tage vor dem Termin. Kommt 14 Ta… | – (Mail) | PHPUnit: Zeitsteuerung und Erinnerungen per Cron; Playwright |
| S-01 | Muss | Seite „Fördermitglied werden“: warum, was der Beitrag bewirkt, Höhe de… | 2× direkt, z. B. „S-01: „Fördermitglied werden“ von Startseite, Mitmachen“ | Playwright |
| S-02 | Muss | Downloads: „Beitrittserklärung Fördermitglied“ und „Spendenformular“ a… | „Beitrittserklärung-PDF verlinkt“ | Playwright |
| S-03 | Soll | Dank an alle, die uns unterstützen, Sponsoren mit Logo, nur mit deren … | – (Soll) | Playwright |
| S-04 | Muss | Beitritt nur mit der unterschriebenen Beitrittserklärung (PDF), kein O… | 1× direkt, z. B. „S-04: Beitritt laut Satzung – Bestätigung, Beitrag, Kin“ | Playwright |
| U-01 | Muss | Leiste je Rolle. Feste untere Leiste mit höchstens 5 festen Bereichen … | – | Playwright gegen die Testseite je Rolle und Bildbreite (320, 375, 1280 px); Abnahme mit Laien |
| U-02 | Muss | Reihenfolge und Rollen-Kombinationen. Eine feste Reihenfolge: Home · I… | – | Playwright gegen die Testseite je Rolle und Bildbreite (320, 375, 1280 px); Abnahme mit Laien |
| U-03 | Muss | Reiter. Unterbereiche als gleich breite Reiter über die ganze Breite, … | – | Playwright gegen die Testseite je Rolle und Bildbreite (320, 375, 1280 px); Abnahme mit Laien |
| U-04 | Muss | Adressen. Jeder Reiter hat eine eigene Adresse (z. B. `#mitglieder/run… | – | Playwright gegen die Testseite je Rolle und Bildbreite (320, 375, 1280 px); Abnahme mit Laien |
| U-05 | Muss | Home für alle. Home auf einer Seite (Lastenheft 1.124, #158; Design fr… | – | Playwright gegen die Testseite je Rolle und Bildbreite (320, 375, 1280 px); Abnahme mit Laien |
| U-06 | Muss | Kopf und Kürzel-Menü. Rechts im Kopf das Kürzel (Initialen im Kreis), … | – | Playwright gegen die Testseite je Rolle und Bildbreite (320, 375, 1280 px); Abnahme mit Laien |
| U-07 | Muss | Hilfe auffindbar. Zusätzlich zum Kürzel-Menü am Ende von „Home“, „Lern… | – | Playwright gegen die Testseite je Rolle und Bildbreite (320, 375, 1280 px); Abnahme mit Laien |
| U-08 | Muss | Zähler. Zahlen nur für „wartet auf mich“ (Freigabe, Anfrage, Pflicht);… | – | Playwright gegen die Testseite je Rolle und Bildbreite (320, 375, 1280 px); Abnahme mit Laien |
| U-09 | Muss | Barrierefreiheit. Tippziele mindestens 44 px. Aktiver Punkt nicht nur … | – | Playwright gegen die Testseite je Rolle und Bildbreite (320, 375, 1280 px); Abnahme mit Laien |
| U-10 | Muss | Große Schrift und Zoom. Bei großer Schrift und Zoom dürfen Beschriftun… | – | Playwright gegen die Testseite je Rolle und Bildbreite (320, 375, 1280 px); Abnahme mit Laien |
| U-11 | Muss | Website, angemeldet. Auf öffentlichen Seiten dieselbe Leiste und derse… | – | Playwright gegen die Testseite je Rolle und Bildbreite (320, 375, 1280 px); Abnahme mit Laien |
| U-12 | Muss | PC. Dieselbe Struktur wie am Handy: gleiche Punkte, Reihenfolge und Re… | – | Playwright gegen die Testseite je Rolle und Bildbreite (320, 375, 1280 px); Abnahme mit Laien |
| U-13 | Muss | Zeitlich begrenzte Arbeit. Erscheint als Karte ganz oben auf „Home“ un… | – | Playwright gegen die Testseite je Rolle und Bildbreite (320, 375, 1280 px); Abnahme mit Laien |
| U-14 | Muss | Regel für Erweiterungen. 1. Weitere Sorte von Bestehendem → Reiter im … | – | Playwright gegen die Testseite je Rolle und Bildbreite (320, 375, 1280 px); Abnahme mit Laien |
| U-15 | Kann | Öffentliche Ansicht. Eintrag im Kürzel-Menü, der den Seiteninhalt so z… | – | Playwright gegen die Testseite je Rolle und Bildbreite (320, 375, 1280 px); Abnahme mit Laien |
| U-16 | Muss | Liste und Arbeitsbereich (einheitliches Muster, Lastenheft 1.119, #154… | – | Playwright gegen die Testseite je Rolle und Bildbreite (320, 375, 1280 px); Abnahme mit Laien |
| U-17 | Muss | Skalen (#224). Schrift 13/16/18/22/28 px, Abstände 4/8/12/16/24/32 px … | – | Playwright gegen die Testseite je Rolle und Bildbreite (320, 375, 1280 px); Abnahme mit Laien |
| U-18 | Muss | Listen (#224). Oben die Suche und der Knopf „Filter“ (mit Zahl der akt… | – | Playwright gegen die Testseite je Rolle und Bildbreite (320, 375, 1280 px); Abnahme mit Laien |
| U-19 | Muss | Erklärtext (#224). Dauerhaft höchstens ein kurzer Satz, sonst ⓘ zum Au… | – | Playwright gegen die Testseite je Rolle und Bildbreite (320, 375, 1280 px); Abnahme mit Laien |
| U-20 | Muss | Leer-Zustände (#224). Leere Neben-Abschnitte (Papierkorb, Gelöscht, Zu… | – | Playwright gegen die Testseite je Rolle und Bildbreite (320, 375, 1280 px); Abnahme mit Laien |
| U-21 | Muss | Status-Etiketten (#224). Etiketten nur bei Abweichung (Entwurf, Wartet… | – | Playwright gegen die Testseite je Rolle und Bildbreite (320, 375, 1280 px); Abnahme mit Laien |
| V-01 | Muss | Eigener, nicht öffentlicher Datentyp „Aktion“: Titel (Pflicht, ≤ 80), … | – | Playwright gegen die Testseite (tests/aktionen.py für Paket 1, V-01 bis V-08, V-60, V-61); übrige IDs folgen mit #199 bis #201 |
| V-02 | Muss | Anlegen, Bearbeiten und „Als Vorlage für nächstes Jahr“ (kopiert Texte… | – | Playwright gegen die Testseite (tests/aktionen.py für Paket 1, V-01 bis V-08, V-60, V-61); übrige IDs folgen mit #199 bis #201 |
| V-03 | Muss | Bearbeiten ist ein eigener Schritt: Die Ansicht einer Aktion zeigt Abl… | – | Playwright gegen die Testseite (tests/aktionen.py für Paket 1, V-01 bis V-08, V-60, V-61); übrige IDs folgen mit #199 bis #201 |
| V-04 | Muss | Ablauf-Leiste Entwurf → Live → Aktionstag → Ende/Archiv, aktueller Sch… | – | Playwright gegen die Testseite (tests/aktionen.py für Paket 1, V-01 bis V-08, V-60, V-61); übrige IDs folgen mit #199 bis #201 |
| V-05 | Muss | Kurzlink + QR-Code entstehen beim Anlegen und bleiben stabil: `/a/<kur… | – | Playwright gegen die Testseite (tests/aktionen.py für Paket 1, V-01 bis V-08, V-60, V-61); übrige IDs folgen mit #199 bis #201 |
| V-06 | Muss | Der Kurzlink zeigt je Phase: vor Live „Ab <Datum> kannst du hier vorbe… | – | Playwright gegen die Testseite (tests/aktionen.py für Paket 1, V-01 bis V-08, V-60, V-61); übrige IDs folgen mit #199 bis #201 |
| V-07 | Muss | Mit „Live ab“ erscheint die Aktion bei Stufe „An“ (V-60) automatisch: … | – | Playwright gegen die Testseite (tests/aktionen.py für Paket 1, V-01 bis V-08, V-60, V-61); übrige IDs folgen mit #199 bis #201 |
| V-08 | Muss | Mitgliederbereich: Reiter Verein › Aktionen (Planer, Kommandanten, Adm… | – | Playwright gegen die Testseite (tests/aktionen.py für Paket 1, V-01 bis V-08, V-60, V-61); übrige IDs folgen mit #199 bis #201 |
| V-10 | Muss | Aktionsseite: Titel, Kurztext, Datum, Abholzeit, Ort; Zeitfenster als … | – | Playwright gegen die Testseite (tests/aktionen.py für Paket 1, V-01 bis V-08, V-60, V-61); übrige IDs folgen mit #199 bis #201 |
| V-11 | Muss | Einstellungen je Aktion: Artikel und Preise (Standard Steckerlfisch 12… | – | Playwright gegen die Testseite (tests/aktionen.py für Paket 1, V-01 bis V-08, V-60, V-61); übrige IDs folgen mit #199 bis #201 |
| V-12 | Muss | Hinweis auf E-Mail-Bestätigung gut sichtbar (gelber Kasten) über dem B… | – | Playwright gegen die Testseite (tests/aktionen.py für Paket 1, V-01 bis V-08, V-60, V-61); übrige IDs folgen mit #199 bis #201 |
| V-13 | Muss | Double-Opt-in: Absenden reserviert die Menge 30 Min. (zählt in „frei“ … | – | Playwright gegen die Testseite (tests/aktionen.py für Paket 1, V-01 bis V-08, V-60, V-61); übrige IDs folgen mit #199 bis #201 |
| V-14 | Muss | Nach Bestellschluss, bei Pause (V-24) oder ausverkauft: kein Formular,… | – | Playwright gegen die Testseite (tests/aktionen.py für Paket 1, V-01 bis V-08, V-60, V-61); übrige IDs folgen mit #199 bis #201 |
| V-20 | Muss | Bestellungen: Stand je Zeitfenster (Fische x/Kontingent mit Balken, Br… | – | Playwright gegen die Testseite (tests/aktionen.py für Paket 1, V-01 bis V-08, V-60, V-61); übrige IDs folgen mit #199 bis #201 |
| V-21 | Muss | Telefondienst (am Handy zuerst): Zeitfenster-Kacheln wie V-10, Menge, … | – | Playwright gegen die Testseite (tests/aktionen.py für Paket 1, V-01 bis V-08, V-60, V-61); übrige IDs folgen mit #199 bis #201 |
| V-22 | Muss | Doppelte Bestellungen = nur Hinweis, nie Sperre: Beim Tippen von Telef… | – | Playwright gegen die Testseite (tests/aktionen.py für Paket 1, V-01 bis V-08, V-60, V-61); übrige IDs folgen mit #199 bis #201 |
| V-23 | Muss | Ausgabe: Liste je Zeitfenster, alphabetisch, Suche nach Name/Nummer, „… | – | Playwright gegen die Testseite (tests/aktionen.py für Paket 1, V-01 bis V-08, V-60, V-61); übrige IDs folgen mit #199 bis #201 |
| V-24 | Muss | Nur Planer (V-02): Online-Bestellung „pausieren / wieder starten“ (Tel… | – | Playwright gegen die Testseite (tests/aktionen.py für Paket 1, V-01 bis V-08, V-60, V-61); übrige IDs folgen mit #199 bis #201 |
| V-25 | Muss | Telefondienst und Ausgabe: eingeteilte Helfer (V-11), Planer, Kommanda… | – | Playwright gegen die Testseite (tests/aktionen.py für Paket 1, V-01 bis V-08, V-60, V-61); übrige IDs folgen mit #199 bis #201 |
| V-26 | Muss | Fischliste als PDF jederzeit für alle mit Zugriff (V-25) als Rückfalle… | – | Playwright gegen die Testseite (tests/aktionen.py für Paket 1, V-01 bis V-08, V-60, V-61); übrige IDs folgen mit #199 bis #201 |
| V-30 | Muss | Nach „Ende“ kommt die Aktion ins Archiv. 7 Tage lang lässt sich das En… | – | Playwright gegen die Testseite (tests/aktionen.py für Paket 1, V-01 bis V-08, V-60, V-61); übrige IDs folgen mit #199 bis #201 |
| V-31 | Muss | Archivansicht: Kennzahlen, Hinweis „🔒 Personenbezogene Daten gelöscht … | – | Playwright gegen die Testseite (tests/aktionen.py für Paket 1, V-01 bis V-08, V-60, V-61); übrige IDs folgen mit #199 bis #201 |
| V-32 | Muss | Datenschutzhinweis zur Vorbestellung (Zweck, Speicherdauer bis Aktions… | – | Playwright gegen die Testseite (tests/aktionen.py für Paket 1, V-01 bis V-08, V-60, V-61); übrige IDs folgen mit #199 bis #201 |
| V-40 | Muss | Honeypot-Feld (still verwerfen), Mindest-Ausfüllzeit 3 s, Rate-Limit ≤… | – | Playwright gegen die Testseite (tests/aktionen.py für Paket 1, V-01 bis V-08, V-60, V-61); übrige IDs folgen mit #199 bis #201 |
| V-41 | Muss | Höchstmenge je Bestellung serverseitig, Kontingent je Fenster unter Da… | – | Playwright gegen die Testseite (tests/aktionen.py für Paket 1, V-01 bis V-08, V-60, V-61); übrige IDs folgen mit #199 bis #201 |
| V-42 | Muss | Idempotenz (B-20): jede Absendung mit Einmal-Kennung; Doppelklick/Neul… | – | Playwright gegen die Testseite (tests/aktionen.py für Paket 1, V-01 bis V-08, V-60, V-61); übrige IDs folgen mit #199 bis #201 |
| V-43 | Muss | Jede Änderung (anlegen, Einstellung, Bestellung, Storno, Abgeholt, Pau… | – | Playwright gegen die Testseite (tests/aktionen.py für Paket 1, V-01 bis V-08, V-60, V-61); übrige IDs folgen mit #199 bis #201 |
| V-50 | Muss | Bestätigung erst nach erfolgreichem Speichern (Commit); bei Fehler kla… | – | Playwright gegen die Testseite (tests/aktionen.py für Paket 1, V-01 bis V-08, V-60, V-61); übrige IDs folgen mit #199 bis #201 |
| V-51 | Muss | Solange eine Aktion mit Vorbestellung live ist: stündliche Sicherung d… | – | Playwright gegen die Testseite (tests/aktionen.py für Paket 1, V-01 bis V-08, V-60, V-61); übrige IDs folgen mit #199 bis #201 |
| V-52 | Muss | Mailversand über SMTP des Hosters (W-09, B-33) mit SPF/DKIM; fehlgesch… | – | Playwright gegen die Testseite (tests/aktionen.py für Paket 1, V-01 bis V-08, V-60, V-61); übrige IDs folgen mit #199 bis #201 |
| V-53 | Soll | Erreichbarkeits-Überwachung (2.6) der Aktionsseite alle 5 Min. während… | – | Playwright gegen die Testseite (tests/aktionen.py für Paket 1, V-01 bis V-08, V-60, V-61); übrige IDs folgen mit #199 bis #201 |
| V-54 | Muss | Papier-Rückfallebene: Fischliste-PDF (V-26) am Vorabend „Alle“, danach… | – | Playwright gegen die Testseite (tests/aktionen.py für Paket 1, V-01 bis V-08, V-60, V-61); übrige IDs folgen mit #199 bis #201 |
| V-55 | Muss | Lasttest: 50 gleichzeitige Bestellungen auf dasselbe Fenster ergeben e… | – | Playwright gegen die Testseite (tests/aktionen.py für Paket 1, V-01 bis V-08, V-60, V-61); übrige IDs folgen mit #199 bis #201 |
| V-60 | Muss | Hauptschalter unter System › Aktionen (später System › Module, #222) m… | – | Playwright gegen die Testseite (tests/aktionen.py für Paket 1, V-01 bis V-08, V-60, V-61); übrige IDs folgen mit #199 bis #201 |
| V-61 | Muss | Beispiel-Aktion „Fischgrillen (Beispiel)“ über den Beispiel-Mechanismu… | – | Playwright gegen die Testseite (tests/aktionen.py für Paket 1, V-01 bis V-08, V-60, V-61); übrige IDs folgen mit #199 bis #201 |
| W-01 | Muss | Für jeden Einsatz-Entwurf und jeden eingereichten Beitrag oder jede ei… | Bereich „Freigabe und DIVERA“ | PHPUnit: Rechte und Pflicht-Häkchen auf dem Server; Playwright: Ablauf |
| W-02 | Muss | Freigabe am Handy: Beiträge und Änderungen der Redaktion im Bereich „F… | Bereich „Freigabe und DIVERA“ | PHPUnit: Rechte und Pflicht-Häkchen auf dem Server; Playwright: Ablauf |
| W-03 | Muss | Vor der Freigabe lassen sich Kurztext und Fotos ergänzen (Regeln wie B… | Bereich „Freigabe und DIVERA“ | PHPUnit: Rechte und Pflicht-Häkchen auf dem Server; Playwright: Ablauf |
| W-04 | Muss | Ohne Pflicht-Häkchen keine Veröffentlichung, serverseitig geprüft. Bei… | 1× direkt, z. B. „W-04/W-10: Korrigiert veröffentlichen nur mit Häkchen“ | PHPUnit: Rechte und Pflicht-Häkchen auf dem Server; Playwright: Ablauf |
| W-05 | Muss | Warnhinweis bei technischer Hilfe: Gibt es Verletzte oder Tote, wird e… | 1× direkt, z. B. „W-05/L-04: Warnhinweis bei technischer Hilfe“ | PHPUnit: Rechte und Pflicht-Häkchen auf dem Server; Playwright: Ablauf |
| W-06 | Muss | Häkchen „Auch auf Instagram“, getrennt von der Veröffentlichung auf de… | 1× direkt, z. B. „W-06: eigenes Häkchen „Auch auf Instagram“ je Einreichu“ | PHPUnit: Rechte und Pflicht-Häkchen auf dem Server; Playwright: Ablauf |
| W-07 | Muss | Einsätze lassen sich verwerfen, Beiträge und Änderungen „Zurück zur Üb… | 5× direkt, z. B. „W-07 (1.74): Hinweisfeld anfangs nicht sichtbar – nur „“ | PHPUnit: Rechte und Pflicht-Häkchen auf dem Server; Playwright: Ablauf |
| W-08 | Muss | Änderungen der Redaktion an Beiträgen erscheinen in der Freigabe als V… | 1× direkt, z. B. „W-08 (1.55): keine Seiten-Änderungen in der Freigabe – “ | PHPUnit: Rechte und Pflicht-Häkchen auf dem Server; Playwright: Ablauf |
| W-09 | Muss | E-Mail an die Kommandanten: Solange etwas auf Freigabe wartet (Einsätz… | Bereich „Freigabe und DIVERA“ | PHPUnit: Rechte und Pflicht-Häkchen auf dem Server; Playwright: Ablauf |
| W-10 | Muss | Kurz korrigieren und Vorschau in der Freigabe (Lastenheft 1.92, #31): … | 5× direkt, z. B. „W-10: „Vorschau“ klappt den Beitrag in der Karte auf“ | PHPUnit: Rechte und Pflicht-Häkchen auf dem Server; Playwright: Ablauf |

**Summe:** 298 Anforderungen. 169 prüft die Demo, 129 lassen sich nur in der echten Website oder von Hand prüfen.

## Sicherheit und Ausfallsicherheit (`test_security.py`)

- **Rechte (B-03):** Rolle × Bereich als Matrix; jede schreibende Aktion und jedes Formular auch ohne sichtbaren Knopf – verbotene ändern nichts und melden „Dafür fehlen dir die Rechte“.
- **Eingaben (N-05, B-20):** Schadcode in allen Formularen aller Rollen und in der Adresse wird nie ausgeführt; jedes Textfeld hat eine Höchstlänge; externe Links nur mit https:// (beim Speichern und bei der Ausgabe).
- **Anmeldung (B-01, B-05, B-08):** keine Meldung verrät, ob es ein Konto gibt; Sperre nach 5 Fehlversuchen, auch beim 2-Faktor-Code; „Passwort vergessen“ antwortet immer gleich; Austritt deaktiviert statt löscht, Beiträge bleiben; eigenes Konto und zweiter Admin geschützt.
- **Ausfall (D-08, A-10, A-11, I-01):** beide Schnittstellen gestört – öffentliche Seiten laufen ohne Fehlermeldung; geänderte DIVERA-Antwort übernimmt nichts; Doppelklick und doppeltes Absenden erzeugen nichts doppelt; 60 wilde Adressen; 1.000 Beiträge.

**In WordPress zusätzlich:** Nonce je Formular, `current_user_can()` je Aktion, PHPCS mit WordPress-Sicherheitsregeln (Escaping, Sanitizing), Security-Header-Scan, Login-Drosselung auf dem Server, Backup-Wiederherstellung auf der Testseite.
