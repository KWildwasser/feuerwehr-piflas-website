# Tests: Quarantäne-Liste (Entwickler-Notiz)

Datei `tests/quarantaene.txt` im WordPress-Repo (Auftrag #122).

- Ein Test, der ohne Codeänderung wechselnd rot/grün ist, kommt dort hinein (eine Zeile: `<test> #<issue>`).
- Die CI führt ihn weiter aus und meldet „QUARANTÄNE“, aber er blockiert das Release nicht (`dev/ci-lauf.sh`).
- Jeder Eintrag braucht ein offenes Issue mit Label `autopilot`.
- Die Liste soll leer sein. Wiederholungen (Retries) gibt es bewusst nicht.
