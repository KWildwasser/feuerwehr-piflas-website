# Webpräsenz Feuerwehr Piflas – Backup & Anleitung zum Weitermachen

Stand: **05.12.2026** · Lastenheft **v1.25** · Demo **v17** · Handbuch **1.20** · Testsuite **732/732 + 68/68 Sicherheit bestanden**

Dieses Paket enthält alles, was bisher entstanden ist: Dokumente, Code, Skripte, Bilder und Vorlagen. Damit kannst du (oder jemand aus dem Verein, oder eine neue Claude-Sitzung) jederzeit nahtlos weitermachen. Es enthält keine Zugangsdaten.

---

## 1. Was ist wo?

| Ordner / Datei | Inhalt |
|---|---|
| `PROJEKT-ANWEISUNGEN.md` | Benutzerdefinierte Anweisungen für das Claude-Projekt (zum Einfügen) |
| `lastenheft/lastenheft-v1.25.md` | Das Lastenheft als Text – verbindliche Grundlage |
| `lastenheft/Lastenheft-Feuerwehr-Piflas-v1.25.pdf` | Dieselbe Fassung zum Drucken, mit Diagramm |
| `lastenheft/make_pdf.py` | Erzeugt das PDF aus der neuesten `lastenheft-vX.Y.md` |
| `lastenheft/CLAUDE.md`, `start-prompt-phase1.txt` | Vorlagen für das Code-Repository und die erste Claude-Code-Sitzung |
| `handbuch/Handbuch-Website-Feuerwehr-Piflas.pdf` | Handbuch Mitgliederbereich 1.20 (alle Rollen) |
| `handbuch/inhalt.html`, `shots.py`, `make.py`, `img/` | Quellen: Text, Bildschirmfotos aus der Demo, PDF-Erzeugung |
| `demo/README.md` | Aufbau der Demo und Zuordnung der Prüfungen zu den Lastenheft-IDs |
| `demo/app-src.html` | Quelltext der Demo – **hier wird geändert** |
| `demo/build.py` → `demo/index.html` | Baut die fertige Demo (eine Datei, läuft offline) |
| `demo/test_app.py`, `demo/testimg/` | Testsuite (732 Prüfungen) = Abnahmeliste für die echte Website |
| `demo/test_security.py` | Sicherheits- und Ausfalltests (68 Prüfungen) |
| `demo/ABDECKUNG.md`, `../tools/abdeckung.py` | Jede Lastenheft-ID mit ihrer Prüfung (Demo und echte Website) |
| `start/ARBEITSPAKETE.md` | 10 Arbeitspakete für Claude Code mit IDs und Abnahme |
| `pitch/` | Pitch-Leitfaden für das Treffen am 26.11. (PDF und Text) |
| `plan/Umsetzungsplan-bis-Weihnachten-2026.pdf`, `plan/umsetzungsplan-bis-weihnachten-2026.md` | Umsetzungsplan bis Weihnachten 2026 (PDF und Text; Online-Fassung siehe Links) |
| `betrieb/schnittstellen.md` | Anleitung „Schnittstellen reparieren“ (DIVERA, Instagram) für die Technik – A-12 |
| `index.html`, `assets/screens/`, `assets/qr-projektseite.svg` | Projektseite auf GitHub Pages (mit QR-Code für den Pitch) |
| `../tools/sketches.py`, `demo/sketches/` | Eigene Skizzen für die Beispiel-Lernthemen (SVG); erzeugt `demo/sketches.js` für die Demo |
| `../tools/make_qr.js` | Erzeugt den QR-Code offline: `node tools/make_qr.js <URL> <ziel.svg>` |
| `demo/handbuch.pdf` | Handbuch, wie es in der Demo nach dem Login verlinkt ist |
| `design/corporate-design.md` | Logo, Farben, Schrift, Gestaltungsprinzipien |
| `design/mockups/` | Frühe Entwürfe (Bürgerinfo, Einsätze, Freigabe) – überholt durch die Demo |
| `assets/logo.svg`, `logo-weiss.svg`, `logo-png/` | Logo aus dem Briefpapier (Vektor und PNG) |
| `assets/grafiken/` | Rote Balken aus den Vereinsgrafiken (SVG), Einsatz siehe `design/corporate-design.md` |
| `assets/briefpapier.docx` | Briefpapier des Vereins (Original) |
| `assets/fotos/` | Bearbeitete Fotos für Demo und Website (zugeschnitten, ohne Metadaten) |
| `assets/fotos-original/` | Ausgangsfotos (ohne Standortdaten) |
| `assets/fonts/` | Roboto, selbst gehostet (OFL-Lizenz) |
| `uebergangsseite/`, `uebergangsseite.zip` | Statische Übergangsseite – fertig zum Hochladen (siehe `LIESMICH.txt`) |

## 2. Links (Stand 23.11.2026)

- **Pitch-Leitfaden 26.11. (online):** https://claude.ai/artifact/LxYATS67T1qvUYUDhmofkL
- **Umsetzungsplan bis Weihnachten 2026 (online):** https://claude.ai/artifact/9NeFg4e1F4VJwP21Mp3VRe
- **Lastenheft (online, mit Kommentarfunktion):** https://claude.ai/artifact/RHi6KHi8Bik2Xaj6imtwuy
- **GitHub (alles, öffentlich):** https://github.com/KWildwasser/feuerwehr-piflas-website
- **Demo öffentlich (GitHub Pages):** https://kwildwasser.github.io/feuerwehr-piflas-website/demo/
- **Projektseite (für den Pitch, mit QR-Code):** https://kwildwasser.github.io/feuerwehr-piflas-website/
- **Demo v17 (Claude-Artefakt, gleicher Link wie zuvor):** https://claude.ai/artifact/JDBEcotDJPXWSgDe7dBzhn
- Ältere, öffentlich geteilte Stände: v4 https://claude.ai/artifact/3zpe9uaMATpMUXYjNNLvS4 · v3 https://claude.ai/artifact/PPtQ5Y7QVMb5PSzn52DTCA (nicht mehr aktuell)
- Partnerfeuerwehren: https://www.ff-ergolding.de/ · https://oberglaim.feuerwehren.bayern/
- Instagram: https://www.instagram.com/feuerwehrpiflas/

Hinweis: Öffentlich geteilte Demos lassen sich nicht mehr überschreiben – jede Änderung danach ergibt eine neue Version mit neuem Link.

## 3. Ändern, bauen, prüfen

Voraussetzung: Python 3.10+.

```bash
pip install playwright pillow markdown pypdf
python -m playwright install chromium

cd demo
python build.py          # erzeugt index.html (ca. 2,3 MB)
python test_app.py       # 2–4 Minuten, Ergebnis: "732 von 732 Prüfungen bestanden", Exit-Code 1 bei Fehlern
python test_security.py  # 1–2 Minuten, "68 von 68 Sicherheits- und Ausfallprüfungen bestanden"

cd ../handbuch
python shots.py          # neue Bildschirmfotos aus der Demo
python make.py           # Handbuch-PDF; danach nach demo/handbuch.pdf kopieren

cd ../lastenheft
python make_pdf.py       # PDF aus der neuesten lastenheft-vX.Y.md
```

Reihenfolge bei jeder Änderung: **Lastenheft (ID) → Demo → Prüfung in test_app.py bzw. test_security.py → `python ../tools/abdeckung.py` (aus `docs/`) → Handbuch-Abschnitt → PDFs → Backup.**

Feste Uhr: Beide Testsuiten starten die Uhr im Browser am 23.11.2026, 12 Uhr (`TESTZEIT` in test_app.py), damit sie an jedem Tag gleich laufen. Die Beispieltermine der Demo liegen relativ zum heutigen Tag.

Regeln für die Demo: Du-Form; Frauen und Männer gleichermaßen ansprechen (neutrale Formen zuerst, sonst beide Formen, keine Sternchen; Ausnahmen Kommandant, Admin und FwDV-Funktionen – N-13); jede Eingabe mit `esc()` ausgeben; keine externen Anfragen. Der Aufbau des Quelltexts steht als Kommentar am Anfang des Skripts in `app-src.html`.

## 4. Nächste Schritte (Reihenfolge)

1. **Übergangsseite online stellen** – `uebergangsseite/LIESMICH.txt`. Vorher Joomla komplett sichern, Logfile-Dauer des Hosters in `datenschutz.html` eintragen.
2. **Pitch am 26.11.** nach dem Pitch-Leitfaden (`pitch/`), danach Entscheidungen laut Umsetzungsplan (`plan/`), Start mit Arbeitspaket 1 (`start/ARBEITSPAKETE.md`). Weitere Vorstellungen beim Gemeinderat und Bürgermeister mit der Projektseite und Demo v17 (QR-Code oben auf der Projektseite – alle testen am eigenen Handy; unten rechts „Demo“ mit Szenarien: Einsatz aus DIVERA, Freigabe-Beispiele, Redaktion reicht ein, Einsatz von Hand, E-Mail an die Kommandanten, Verlauf und Rückgängig, Lernen, Störung simulieren).
3. **Betriebsvariante entscheiden** (Lastenheft 4.3): Wer betreut die Seite? Ohne zwei Admins → Wartung durch Dienstleister.
4. **Offene Punkte** aus Lastenheft Abschnitt 5 einsammeln (Kommandant, Ortsteile, Pflege der Vereinsseite durch den Vorstand (Satzung § 9), Vereinsname laut Satzung § 1, Namen der Vorstandschaft, Jubiläumstermine, Fahrzeugtypen, Namen der Fotografinnen und Fotografen, PDFs, Förderbeitrag …).
5. **Phase 0** (Zugänge, Hosting-Prüfung, DIVERA-API, Instagram-Business-Konto), dann **Phase 1** mit Claude Code und dem Start-Prompt.

## 5. So geht es in einer neuen Claude-Sitzung weiter

Dieses ZIP hochladen und z. B. schreiben:

> Hier ist das Backup unserer Website-Planung für die Feuerwehr Piflas (Stand 04.12.2026). Lies zuerst WEITERMACHEN.md und lastenheft/lastenheft-v1.25.md. Baue die Demo mit demo/build.py und prüfe sie mit demo/test_app.py. Danach möchte ich: …

Für die eigentliche Umsetzung mit Claude Code: neues Repository anlegen, `lastenheft/CLAUDE.md` ins Wurzelverzeichnis, `lastenheft/lastenheft-v1.25.md` nach `docs/lastenheft.md`, das Handbuch nach `docs/handbuch/`, `betrieb/` nach `docs/betrieb/`, den Ordner `demo/` nach `docs/referenz-demo/`, dann `start-prompt-phase1.txt` verwenden.

## 6. Wichtige Entscheidungen (Kurzfassung)

**Grundlagen**
- **WordPress** auf dem Vereins-Hosting, weil Mitglieder mit eigenen Konten pflegen. **Wartbarkeit** durch Ehrenamtliche ist Leitprinzip (A-01 bis A-12).
- **Keine Spenden online** (Festlegung des Projekts, Vorstand bestätigt noch; die Satzung erlaubt Spenden, § 12), **Beitritt nur schriftlich** per PDF (Satzung § 4, S-04), **keine Cookies, keine Drittanbieter** (N-01).
- **Du-Form**, Frauen und Männer gleichermaßen ansprechen (N-13); Ausnahmen „Kommandant“, „Admin“ und FwDV-Funktionen.

**Sicherheit und Tests**
- Jede schreibende Aktion prüft die Rolle selbst, nicht nur den sichtbaren Knopf (B-03, N-05). Externe Links nur https://. Jedes Textfeld mit Höchstlänge, doppeltes Absenden erzeugt nichts doppelt (B-20).
- Anmelde-Sperre nach 5 Fehlversuchen für 15 Minuten (Annahme), „Passwort vergessen“ ohne Konto-Verrat (B-05); Austritt deaktiviert statt löscht (B-08).
- Jede ID hat in `demo/ABDECKUNG.md` eine Prüfung in der Demo oder eine festgelegte Prüfung für die echte Website.

**Gestaltung**
- **Buttons als Balken (N-08, N-14):** alle Buttons als schräger Balken; wichtige Buttons und Hervorhebungen mit der Balken-Grafik der Corporate Identity – nie gestaucht oder abgeschnitten, einheitlich 48 px hoch, sonst einfaches Parallelogramm.
- Ruhig und hochwertig: weiße Karten mit weichem Schatten statt Rahmen, helle Filter-Knöpfe, dünne Kopflinie mit rotem Akzent, leichtere Platzhalter und Jubiläumsband (Demo v17). Rot #CD1719 und Roboto bleiben; Kontrast und 44-px-Tippziele werden in der Testsuite geprüft. Im Theme als zentrale Stil-Datei umsetzen, nicht je Seite.

**Konten und Rechte**
- Nur per **Einladung**, **eine Rolle je Konto**, immer **zwei Admins**. Rollen: Admin, Kommandant · Freigabe, Redaktion, Bereichsredaktion, Mitglied (nur Lernen). Admins ändern Rollen am Konto (B-02).
- **Bearbeiten und Ausblenden** gemäß Rolle, **Löschen** nur Admins mit 30 Tagen Papierkorb (B-14 bis B-16). **Rückgängig** überall, **Verlauf** je Inhalt (B-07, B-17).
- **Angemeldet bleiben:** nach dem Speichern in der Ansicht, auch öffentliche Seiten mit Kopf und unterer Leiste; rote Zähler zeigen, wo etwas zu tun ist (B-10, B-22, B-23).

**Einsätze und Freigabe**
- **DIVERA** datensparsam (Einsatzart, Ortsteil oder Gemeinde, gerundete Uhrzeit, Fahrzeuge), Freigabe durch den Kommandanten mit Pflicht-Häkchen, frühestens 2 Std. nach Alarm; **Einsatz von Hand** bei Störungen (D-01 bis D-09).
- **Freigabe als Vergleich** (W-08); **E-Mail** an die Kommandanten nur als Hinweis mit Link, ohne Inhalte (W-09).
- **Schnittstellen** austauschbar mit Fehlercodes, Diagnose, Notbetrieb und Reparatur-Anleitung (A-10 bis A-12).

**Lernen (2.12, 2.13)**
- Monatsthema vom Kommandanten, in Schritten am Handy mit Skizzen je Abschnitt (nur eigene, mit Bildbeschreibung), 5 Fragen, bestanden ab 4; Themenplan für 12 Monate.
- Ergebnisse nur für die Person selbst und die Kommandanten, keine Rangliste, Löschfrist 3 Jahre (Annahme). Lehrmaterial der Feuerwehrschulen nur verlinken. Offen: Verantwortlicher und Rechtsgrundlage (L-15).

**Inhalte**
- Kopf ohne Notruf-Knopf (112 auf der Startseite); im Menü ganz oben ein dunkelgrauer Knopf „Anmelden“, Gruppen Aktuell, Mitmachen, Ratgeber, Über uns; Partnerfeuerwehren eigene Seite; **Jubiläum 2027** zeitgesteuert.
- **Seiten pflegen** (Verein, Chronik, Fahrzeuge, Ausrüstung) durch alle Rollen, Redaktion über die Freigabe (B-21). Bildnachweis „Fotos: Feuerwehr Piflas“.

## 7. Datenschutz-Hinweis zu diesem Paket

Die Fotos sind ohne Standortdaten. Das Paket enthält keine Zugangsdaten, Passwörter oder Schlüssel – und soll auch künftig keine enthalten. Die Demo enthält nur erfundene Beispielpersonen (z. B. Max Mustermann, Erika Musterfrau, Jonas Beispiel, Mia Muster) und erfundene Archiv-Beispiele für Einsätze 2016–2024 und Berichte 2019–2025.
