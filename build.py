"""Erzeugt alle Seiten. Neue App: Eintrag in APPS ergaenzen, 'python build.py' ausfuehren, committen, pushen."""
import os, html

FIRMA = "Algebra Informatics GbR"
STRASSE = "Meißnerstr. 55"
ORT = "70736 Fellbach"
LAND = "Deutschland"
MAIL = "info@algebra-informatics.com"
IMPRESSUM = "https://algebra-informatics.com/impressum"
STAND = "6. Dezember 2026"

APPS = {
    "provly": {
        "name": "BarbersProvisly",
        "beschreibung": "BarbersProvisly ist eine App zur Erfassung von Umsätzen und zur Berechnung von Provisionen für Mitarbeiter.",
        "daten": [
            ("E-Mail-Adresse und Passwort (das Passwort wird von Firebase Authentication nur als Hash gespeichert)", "Registrierung und Anmeldung", "Art. 6 Abs. 1 lit. b DSGVO (Vertrag)"),
            ("Von Ihnen eingegebene Inhalte: Mitarbeiternamen, Tagesumsätze, Provisionssätze, historische Umsätze", "Bereitstellung der App-Funktionen und Synchronisierung zwischen Geräten", "Art. 6 Abs. 1 lit. b DSGVO"),
            ("Technische Angaben, z. B. Zeitstempel der letzten Änderung", "Betrieb der Synchronisierung", "Art. 6 Abs. 1 lit. f DSGVO (berechtigtes Interesse)"),
        ],
        "dienste": "Google Firebase (Firebase Authentication und Cloud Firestore) der Google Ireland Limited, Gordon House, Barrow Street, Dublin 4, Irland, bzw. Google LLC, USA",
        "lokal": "Zusätzlich speichert die App Ihre Eingaben lokal auf dem Gerät (SharedPreferences), damit sie auch ohne Verbindung verfügbar sind. Beim Drucken oder Teilen eines PDF-Berichts verlassen Daten Ihr Gerät nur auf Ihre ausdrückliche Veranlassung.",
        "loeschweg": "Einstellungen (Zahnrad auf dem Dashboard) → <strong>Konto löschen</strong> → Passwort zur Bestätigung eingeben",
    },
}

def page(title, sub, body, depth):
    up = "../" * depth
    return f"""<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} – {FIRMA}</title><link rel="stylesheet" href="{up}assets/style.css"></head>
<body><header><div class="w"><h1>{html.escape(title)}</h1><p>{html.escape(sub)}</p></div></header>
<main>{body}</main>
<footer><div class="w"><a href="{up}">Übersicht</a><a href="{IMPRESSUM}">Impressum</a></div><div class="w">© 2026 {FIRMA}</div></footer></body></html>
"""

ADR = f"{FIRMA}<br>{STRASSE}<br>{ORT}<br>{LAND}<br>E-Mail: <a href=\"mailto:{MAIL}\">{MAIL}</a>"

def privacy(a):
    rows = "".join(f"<tr><td>{d}</td><td>{z}</td><td>{r}</td></tr>" for d, z, r in a["daten"])
    body = f"""<p class="note">Stand: {STAND}</p>
<h2>1. Verantwortlicher</h2><p>{ADR}</p>
<h2>2. Worum geht es</h2><p>{a['beschreibung']}</p>
<h2>3. Welche Daten wir verarbeiten</h2>
<table><tr><th>Daten</th><th>Zweck</th><th>Rechtsgrundlage</th></tr>{rows}</table>
<p>Wir erheben keine Standortdaten, verwenden keine Werbekennung und setzen kein Tracking und keine Analyse-Dienste ein. Es werden keine Daten zu Werbezwecken weitergegeben oder verkauft.</p>
<h2>4. Auftragsverarbeiter und Drittländer</h2>
<p>Ihre Daten werden bei {a['dienste']}, als Auftragsverarbeiter gespeichert und verarbeitet. Eine Übermittlung in die USA kann nicht ausgeschlossen werden. Sie erfolgt auf Grundlage der EU-Standardvertragsklauseln bzw. des EU-US Data Privacy Framework.</p>
<h2>5. Lokale Speicherung</h2><p>{a['lokal']}</p>
<h2>6. Speicherdauer und Löschung</h2>
<p>Wir speichern Ihre Daten, solange Ihr Konto besteht. Sie können Ihr Konto und alle zugehörigen Daten jederzeit selbst in der App löschen: {a['loeschweg']}. Details finden Sie unter <a href="../delete-account/">Konto und Daten löschen</a>.</p>
<h2>7. Ihre Rechte</h2>
<p>Sie haben das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit und Widerspruch (Art. 15–21 DSGVO) sowie das Recht auf Beschwerde bei einer Datenschutz-Aufsichtsbehörde, in Baden-Württemberg beim Landesbeauftragten für den Datenschutz und die Informationsfreiheit. Schreiben Sie uns dazu an <a href="mailto:{MAIL}">{MAIL}</a>.</p>
<h2>8. Besuch dieser Webseite</h2>
<p>Diese Seite wird über GitHub Pages (GitHub Inc., USA) bereitgestellt. Dabei kann GitHub technisch bedingt Ihre IP-Adresse in Server-Logs verarbeiten. Wir setzen keine Cookies und keine Analyse-Werkzeuge ein.</p>
<h2>9. Änderungen</h2><p>Wir passen diese Erklärung an, wenn sich die App oder die Rechtslage ändert. Die aktuelle Fassung finden Sie stets unter dieser Adresse.</p>"""
    return page(f"Datenschutzerklärung – {a['name']}", FIRMA, body, 2)

def delete(a):
    body = f"""<p class="note">{a['name']} – Stand: {STAND}</p>
<h2>In der App löschen (empfohlen)</h2>
<ol><li>{a['name']} öffnen und anmelden.</li><li>{a['loeschweg']}.</li><li>Die Löschung bestätigen.</li></ol>
<p>Dabei werden Ihr Konto und alle zugehörigen Daten bei uns und bei unserem Dienstleister (Google Firebase) sowie die lokal gespeicherten Daten auf dem Gerät gelöscht. Dieser Vorgang ist endgültig und kann nicht rückgängig gemacht werden.</p>
<h2>Löschung per E-Mail anfordern</h2>
<p>Falls Sie die App nicht mehr nutzen können, senden Sie uns eine E-Mail an <a href="mailto:{MAIL}">{MAIL}</a> mit dem Betreff „Konto löschen – {a['name']}“ von der E-Mail-Adresse, mit der Sie sich registriert haben. Wir löschen Ihr Konto samt Daten und bestätigen die Löschung, in der Regel innerhalb weniger Tage, spätestens innerhalb eines Monats.</p>
<h2>Welche Daten werden gelöscht?</h2>
<ul><li>Konto (E-Mail-Adresse, Anmeldedaten)</li><li>Mitarbeiter, Umsätze, Provisionen und historische Daten</li></ul>
<p>Gesetzliche Aufbewahrungspflichten betreffen diese Daten nicht, da wir keine Rechnungs- oder Zahlungsdaten über die App speichern.</p>
<p>Weitere Informationen: <a href="../privacy/">Datenschutzerklärung</a>.</p>"""
    return page(f"Konto und Daten löschen – {a['name']}", FIRMA, body, 2)

def index():
    items = "".join(f"<li><strong>{a['name']}</strong>: <a href=\"{k}/privacy/\">Datenschutzerklärung</a> · <a href=\"{k}/delete-account/\">Konto und Daten löschen</a></li>" for k, a in APPS.items())
    body = f"<p>Rechtliche Informationen zu den Apps der {FIRMA}.</p><ul>{items}</ul><h2>Anbieter</h2><p>{ADR}</p><p><a href=\"{IMPRESSUM}\">Impressum</a></p>"
    return page("Rechtliches zu unseren Apps", FIRMA, body, 0)

def write(path, text):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    open(path, "w", encoding="utf-8", newline="\n").write(text)

write("index.html", index())
for k, a in APPS.items():
    write(f"{k}/privacy/index.html", privacy(a))
    write(f"{k}/delete-account/index.html", delete(a))
print("ok", list(APPS))
