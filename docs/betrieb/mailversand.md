# Mailversand einrichten – zuverlässige Zustellung (A-15)

**Für wen:** Admins der Website (keine Programmierkenntnisse nötig).
**Ziel:** Alle Mails der Website (Einladungen, Lern-Erinnerungen, Freigabe-Hinweise, Rundmails, Mitmach-Anfragen) kommen im Posteingang an, nicht im Spam.
**Grundlage:** Lastenheft v1.67, A-15 (Zustellung), A-14 (Postausgang), A-05 (bekannte Plugins).

## Warum

Ohne eigenes Postfach verschickt WordPress über den Webspace als `wordpress@…` und **ohne DKIM-Signatur**.
Viele Anbieter (GMX, Web.de, Gmail, Outlook) sortieren solche Mails in den Spam – so ist es mit den ersten Einladungen passiert.
Über ein IONOS-Postfach per SMTP signiert IONOS jede Mail (DKIM-Schlüssel `s1-ionos`/`s2-ionos` sind für die Domain schon im DNS),
und SPF der Domain (`include:_spf-eu.ionos.com`) passt zum Absender.

## Schritte

1. **Postfach anlegen** – IONOS-Kundenbereich → E-Mail → Postfach, z. B. `noreply@feuerwehr-piflas.de`.
   Langes, eigenes Passwort; im Passwort-Manager des Vereins ablegen (A-07).
2. **Plugin „WP Mail SMTP“** (kostenlos) im WordPress-Backend installieren und aktivieren; Assistent überspringen.
3. **WP Mail SMTP → Einstellungen**
   - Absender-E-Mail: `noreply@feuerwehr-piflas.de`, **„Absender-E-Mail erzwingen“** an
   - Absender-Name: `Feuerwehr Piflas`, **erzwingen** an
   - Mailer: **Anderer SMTP**
   - SMTP-Host `smtp.ionos.de`, Verschlüsselung **TLS**, Port **587**, Authentifizierung an
   - Benutzername: die Postfach-Adresse, Passwort: das Postfach-Passwort
4. **Prüfen** – Mitgliederbereich → System:
   - Test-Mail an die eigene Adresse → kommt im **Posteingang** an
   - **Postausgang** zeigt „Gesendet“
   - **Ampel „E-Mail-Versand“** ist grün und nennt den Absender

## Wenn es nicht klappt

| Anzeige | Bedeutung | Was tun |
| --- | --- | --- |
| Ampel „E-Mail-Versand“ gelb | WP Mail SMTP fehlt oder steht noch auf „Standard (PHP)“ | Schritt 2 und 3 |
| Postausgang „Fehlgeschlagen: SMTP Error: Could not authenticate“ | Passwort oder Benutzername falsch | In WP Mail SMTP neu eintragen |
| Postausgang „Gesendet“, Mail trotzdem im Spam | Absender nicht erzwungen oder anderes Postfach | Schritt 3 prüfen; Absender muss die Postfach-Adresse sein |
| Postausgang „Fehlgeschlagen: Connection timed out“ | Port oder Verschlüsselung falsch | Port 587 mit TLS (alternativ 465 mit SSL) |

Das Passwort gehört nie in eine Mail, in das Handbuch oder in den Code.
Die Website selbst speichert keinen Mailinhalt (A-14).
