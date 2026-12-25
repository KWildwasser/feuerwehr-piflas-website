import re, base64, markdown, asyncio
from pathlib import Path
from playwright.async_api import async_playwright
from pypdf import PdfWriter, PdfReader
"""Erzeugt das Lastenheft als druckfertiges PDF (Deckblatt, Inhaltsverzeichnis, Diagramm).
Aufruf: python make_pdf.py   – nimmt die neueste lastenheft-vX.Y.md im selben Ordner (oder in ../lastenheft)
und schreibt Lastenheft-Feuerwehr-Piflas-vX.Y.pdf daneben. Braucht: pip install markdown playwright pypdf
Satz (#513): Der Text kommt unverändert aus der .md. Jede Anforderung wird ein Block (Kopfzeile mit ID, Bereich und Priorität,
darunter der Text in voller Breite), kurze Blöcke und Tabellenzeilen bleiben auf einer Seite, das Verzeichnis nennt die Seiten.
Vor dem Einreichen jede Seite als Bild ansehen."""
import tempfile
HERE = Path(__file__).resolve().parent
L = HERE if list(HERE.glob('lastenheft-v*.md')) else HERE.parent / 'lastenheft'
def find(*c): return next(Path(x) for x in c if Path(x).exists())
SRC = max(L.glob('lastenheft-v*.md'), key=lambda f: tuple(int(x) for x in re.findall(r'\d+', f.stem)))
VER = '.'.join(re.findall(r'\d+', SRC.stem))
src = SRC.read_text()
REF = re.search(r'Referenz: (Demo \S+) und (Handbuch [\d.]+)', src); NTEST = re.search(r'Testsuite \((\d+) Prüfungen\)', src).group(1)
STAND = re.search(r'^(\d\d\.\d\d\.\d{4})', src.split('\n')[2]).group(1)
T = Path(tempfile.mkdtemp())
ROOT = L.parent
mark = '*[Architekturdiagramm: DIVERA, WordPress, Instagram, Mitglieder, GitHub, Website-Besuch – siehe Online-Dokument bzw. PDF]*'
assert mark in src
p1, p2 = src.split(mark)
# Titelzeilen raus (stehen auf dem Deckblatt)
p1 = re.sub(r'^# .*?\n\n\d\d\.\d\d\.\d{4} · .*?\n\n', '', p1, flags=re.S)
DIAG = '''<figure class="diag"><svg viewBox="0 0 760 330" xmlns="http://www.w3.org/2000/svg" font-family="FwText, sans-serif">
<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#8a8d91"/></marker></defs>
<style>.b{fill:#fff;stroke:#c9c6bf;stroke-width:1.5}.t{font-size:14px;font-weight:700;fill:#202124}.s{font-size:11.5px;fill:#5f6368}.l{font-size:11px;fill:#6b6e73}.ln{stroke:#8a8d91;stroke-width:1.4;fill:none;marker-end:url(#a)}</style>
<rect class="b" x="10" y="20" width="210" height="80" rx="10"/><text class="t" x="24" y="46">DIVERA 24/7</text><text class="s" x="24" y="66">Alarme und Termine</text><text class="s" x="24" y="82">per API (Zugangsschlüssel)</text>
<rect x="275" y="14" width="210" height="140" rx="10" fill="#FDECEC" stroke="#C50E1F" stroke-width="2.2"/><text class="t" x="289" y="40" fill="#A31012">WordPress (euer Hosting)</text>
<text class="s" x="289" y="62">Theme „ff-piflas“</text><text class="s" x="289" y="79">Plugin Einsatzverwaltung</text><text class="s" x="289" y="96">Plugin ff-piflas-connect</text><text class="s" x="289" y="113">Rollen, 2FA, Backups, Ampel</text><text class="s" x="289" y="132" font-weight="700">Entwurf → Freigabe → online</text>
<rect class="b" x="540" y="20" width="210" height="80" rx="10"/><text class="t" x="554" y="46">Instagram</text><text class="s" x="554" y="66">Business-Konto</text><text class="s" x="554" y="82">Vorschau lesen, Posts veröffentlichen</text>
<rect class="b" x="10" y="230" width="210" height="80" rx="10"/><text class="t" x="24" y="256">Mitglieder mit Konto</text><text class="s" x="24" y="276">Admins, Kommandant, Redaktion</text><text class="s" x="24" y="292">Login mit 2FA, am Handy</text>
<rect class="b" x="275" y="230" width="210" height="80" rx="10"/><text class="t" x="289" y="256">GitHub</text><text class="s" x="289" y="276">Code für Theme und Plugin</text><text class="s" x="289" y="292">Deploy per SFTP</text>
<rect class="b" x="540" y="230" width="210" height="80" rx="10"/><text class="t" x="554" y="256">Website-Besuch</text><text class="s" x="554" y="276">Website ohne Cookies</text><text class="s" x="554" y="292">und ohne Tracking</text>
<path class="ln" d="M220,60 H273"/><text class="l" x="230" y="52">Sync</text>
<path class="ln" d="M485,48 H538"/><text class="l" x="497" y="42">Post</text>
<path class="ln" d="M540,76 H487"/><text class="l" x="497" y="92">Vorschau</text>
<path class="ln" d="M115,230 V130 H273"/><text class="l" x="125" y="124">pflegen, freigeben</text>
<path class="ln" d="M380,230 V156"/><text class="l" x="388" y="200">Updates</text>
<path class="ln" d="M485,130 H645 V228"/><text class="l" x="560" y="124">Website</text>
</svg><figcaption>Architektur: Mitglieder pflegen WordPress, DIVERA und Instagram laufen automatisch mit.</figcaption></figure>'''
md = p1.rstrip() + '\n\n@@DIAG@@\n\n' + p2.lstrip()

# ---- Anforderungen als Blöcke: Tabellen mit der ersten Spalte „ID“ werden hier selbst gesetzt
PRIO = r'(?:Muss|Soll|Kann)'
def zellen(zeile):
    """Spalten einer Tabellenzeile; ein | in `Code` trennt nicht."""
    z = re.sub(r'`[^`]*`', lambda m: m.group(0).replace('|', '\x00'), zeile.strip())
    return [c.strip().replace('\x00', '|') for c in re.sub(r'^\||\|$', '', z).split('|')]
def satz(text):
    text = ''.join(t if t.startswith('`') else re.sub(r'<(?=[^<>]+>)', '&lt;', t) for t in re.split(r'(`[^`]*`)', text))   # „<Name>“ ist Text, kein HTML
    return re.sub(r'^<p>|</p>$', '', markdown.markdown('\u2060' + text).strip()).replace('\u2060', '')
def absaetze(text):
    """Absatz vor jedem fetten Zwischentitel („… Satzende. **Titel:** …“)."""
    teile = re.split(r'(?<=[.!?:)“])\s+(?<!\(\d\) )(?=(?:\(\d\) )?\*\*[^*]+?(?:[:.]\*\*|\*\*:))', text)
    return ''.join(f'<p>{satz(t)}</p>' for t in teile if t)
def block(kopf, c):
    if kopf[-1] != 'Prio' and len(c) == len(kopf) + 1 and re.fullmatch(PRIO, c[-1]): kopf = kopf + ['Prio']   # Priorität ohne eigene Überschrift
    if len(c) > len(kopf) and not re.fullmatch(PRIO, c[len(kopf)-1]) and re.fullmatch(PRIO, c[-1]):   # | mitten im Text: gehört zum Text
        n = len(kopf) - 2; c = c[:n] + [' | '.join(c[n:-1]), c[-1]]
    prio = nach = hinweis = ''; rest = c[1:]
    if kopf[-1] == 'Prio' or len(c) > len(kopf):
        letzte = rest.pop(); m = re.match(rf'(.*?)\b({PRIO})\b\s*(.*)$', letzte, re.S)
        if m and len(m.group(1)) < 80: hinweis, prio, nach = m.group(1).strip(), m.group(2), m.group(3)
        else: hinweis = letzte
    namen = kopf[1:1+len(rest)]; assert len(rest) == len(namen), c[0]
    titel = vor = ''
    if len(rest) > 1:   # Bereich, Thema oder Grundlage steht in der Kopfzeile; hängt Text daran, kommt er als Absatz darunter
        m = re.match(r'(.*?)\s*(\*\*.*)$', rest[0], re.S)
        titel, vor = (m.group(1), m.group(2)) if m else (rest[0], '')
        if len(titel) > 90:
            w = titel.split(' ', 1); titel, vor = w[0], (w[1] + ' ' + vor).strip()
        rest, namen = rest[1:], namen[1:]
    text = (absaetze(vor) if vor else '') + absaetze(rest[0]) + (absaetze(nach) if nach else '')
    for name, wert in zip(namen[1:], rest[1:]): text += f'<p><span class="feld">{name}:</span> {satz(wert)}</p>'
    kurz = ' kurz' if sum(map(len, c)) < 1000 else ''
    return (f'<section class="anf{kurz}"><div class="ak"><b class="id">{c[0]}</b><span class="tit">{satz(titel) if titel else ""}</span>'
            + (f'<span class="hin">{satz(hinweis)}</span>' if hinweis else '') + (f'<b class="prio {prio.lower()}">{prio}</b>' if prio else '') + f'</div>{text}</section>')
bloecke = []
def tabelle(m):
    z = m.group(0).strip().split('\n'); kopf = zellen(z[0])
    for x in z[2:]: bloecke.append(block(kopf, zellen(x)))
    return '\n'.join(f'@@ANF{i}@@\n' for i in range(len(bloecke) - len(z) + 2, len(bloecke))) + '\n'
md = re.sub(r'^\| ID \|.*\n(?:\|.*(?:\n|$))+', tabelle, md, flags=re.M)
# Unterpunkte sind in der .md um 2 oder 3 Zeichen eingerückt, die Bibliothek braucht 4
md = re.sub(r'^ {2,3}(?=[-*] )', '    ', md, flags=re.M)
html = markdown.markdown(md, extensions=['tables','fenced_code','sane_lists'])
html = re.sub(r'<p>@@ANF(\d+)@@</p>', lambda m: bloecke[int(m.group(1))], html); assert '@@ANF' not in html
html = html.replace('<p>@@DIAG@@</p>', DIAG)
html = html.replace('<li>[ ] ', '<li class="cb">').replace('<li>\n<p>[ ] ', '<li class="cb">\n<p>').replace('<li>[x] ', '<li class="cb x">')
# Inhaltsverzeichnis aus h2/h3
toc=[]; n=[0]
def hid(m):
    n[0]+=1; lvl, txt = m.group(1), m.group(2); i=f'h{n[0]}'; toc.append((lvl, re.sub('<.*?>','',txt), i)); return f'<h{lvl} id="{i}">{txt}</h{lvl}>'
html = re.sub(r'<h([23])>(.*?)</h\1>', hid, html)
html = html.replace('<table>\n<thead>\n<tr>\n<th>Baustein</th>', '<table class="bs">\n<thead>\n<tr>\n<th>Baustein</th>')
def verzeichnis(seiten):
    return '<nav class="toc"><h2>Inhalt</h2><ol>' + ''.join(f'<li class="l{l}"><a href="#{i}"><span>{t}</span><b>{seiten.get(i, "")}</b></a></li>' for l,t,i in toc) + '</ol></nav>'
logo = base64.b64encode(find(ROOT/'assets'/'logo.svg', '/home/claude/ff-piflas-start/logo.svg').read_bytes()).decode()
font = base64.b64encode(find(ROOT/'assets'/'fonts'/'roboto-sub.woff', '/home/claude/fonts/roboto-sub.woff').read_bytes()).decode()
css = f'''
@font-face{{font-family:FwText;src:url(data:font/woff;base64,{font}) format("woff");font-weight:100 900;font-stretch:100%}}
@font-face{{font-family:FwCond;src:url(data:font/woff;base64,{font}) format("woff");font-weight:100 900;font-stretch:75%}}
@page{{size:A4;margin:22mm 18mm 20mm 18mm}}

*{{box-sizing:border-box}}
body{{font-family:FwText,sans-serif;font-size:9.6pt;line-height:1.45;color:#202124;margin:0}}
.cover{{height:296mm;width:210mm;position:relative;page-break-after:always;padding:30mm 22mm;background:#fff}}
.cover .bar{{position:absolute;left:0;top:0;bottom:0;width:12mm;background:#C50E1F}}
.cover img{{width:95mm}}
.cover h1{{font-family:FwCond;font-weight:800;font-size:38pt;line-height:1.05;margin:38mm 0 6mm;color:#202124}}
.cover .sub{{font-size:15pt;color:#5f6368;margin:0 0 18mm}}
.cover table.meta{{width:auto;border:0;font-size:11pt}}
.cover table.meta td{{border:0;padding:3px 18px 3px 0;background:none}}
.cover table.meta td:first-child{{color:#6b6e73}}
.cover .foot{{position:absolute;left:22mm;right:22mm;bottom:22mm;font-size:9pt;color:#6b6e73;border-top:2px solid #C50E1F;padding-top:4mm}}
.toc{{page-break-after:always}}
.toc ol{{list-style:none;padding:0;margin:0}}
.toc li{{padding:3px 0;border-bottom:1px dotted #d6d3cc}}
.toc li.l3{{padding-left:9mm;color:#3c4043}}
.toc li.l2{{font-weight:700;margin-top:6px}}
.toc a{{color:inherit;text-decoration:none;display:flex;justify-content:space-between;gap:4mm}} .toc a b{{font-weight:inherit;font-variant-numeric:tabular-nums}}
h2{{font-family:FwCond;font-weight:800;font-size:19pt;color:#C50E1F;margin:0 0 4mm;padding-bottom:2mm;border-bottom:2px solid #C50E1F;page-break-after:avoid}}
main h2{{margin-top:12mm}}
main h2:first-child{{margin-top:0}}
h3{{font-family:FwCond;font-weight:700;font-size:13.5pt;margin:7mm 0 2.5mm;page-break-after:avoid;color:#202124}}
p{{margin:0 0 2.5mm;orphans:3;widows:3}}
strong{{font-weight:700}}
ul,ol{{margin:0 0 3mm;padding-left:6mm}} li{{margin:0 0 1mm;break-inside:avoid}} li>ul{{margin:1mm 0 1mm}}
ul:not(:has(>li:nth-child(11))),ol:not(:has(>li:nth-child(11)),:has(ul)),table:not(:has(tbody>tr:nth-child(13))){{break-inside:avoid}} h3+p:has(+.anf),p:has(+table),p:has(+ul),p:has(+ol){{break-after:avoid}}
li.cb{{list-style:none;margin-left:-5mm}} li.cb::before{{content:"☐ ";font-size:11pt;color:#C50E1F}} li.cb.x::before{{content:"☑ "}}
.anf{{margin:0 0 3.5mm}} .anf.kurz{{break-inside:avoid}}
.ak{{display:flex;align-items:baseline;gap:3mm;background:#f4f3f0;border-left:3px solid #C50E1F;padding:1.2mm 3mm;margin:0 0 1.5mm;break-after:avoid;break-inside:avoid}}
.ak .id{{color:#A31012;white-space:nowrap}} .ak .tit{{flex:1;font-weight:700}} .ak .hin{{color:#5f6368;font-size:8.6pt}} .ak .prio{{white-space:nowrap}}
.anf p{{margin:0 3mm 1.6mm}} .feld{{color:#5f6368}}
.muss{{color:#A31012}} .soll{{color:#8a5a00}} .kann{{color:#5f6368}}
table{{width:100%;border-collapse:collapse;margin:1mm 0 4mm;font-size:8.6pt;page-break-inside:auto}}
thead{{display:table-header-group}}
tr{{page-break-inside:avoid}}
th{{background:#202124;color:#fff;text-align:left;font-weight:700;padding:4px 6px}}
td{{border-bottom:1px solid #e3e0da;padding:4px 6px;vertical-align:top}}
tbody tr:nth-child(even) td{{background:#f7f6f3}}
code{{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:8pt;background:#f1efea;padding:0 3px;border-radius:3px}}
pre{{background:#f7f6f3;border-left:3px solid #C50E1F;padding:3mm 4mm;font-size:7.6pt;line-height:1.4;white-space:pre-wrap;page-break-inside:auto}}
pre code{{background:none;padding:0}}
a{{color:#A31012}}
table.bs td:nth-child(1){{width:24%;font-weight:700}} table.bs td:nth-child(2){{width:38%}} table.bs td:nth-child(3){{width:38%}}
figure.diag{{margin:3mm 0 5mm;page-break-inside:avoid}} figure.diag svg{{width:100%;height:auto}}
figcaption{{font-size:8.5pt;color:#6b6e73;margin-top:2mm}}
'''
doc = f'''<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>Lastenheft Webpräsenz Feuerwehr Piflas v{VER}</title><style>{css}</style></head><body>
<!--C--><section class="cover"><div class="bar"></div><img src="data:image/svg+xml;base64,{logo}" alt="Feuerwehr Piflas">
<h1>Lastenheft &amp;<br>Umsetzungsplan</h1><p class="sub">Webpräsenz der Freiwilligen Feuerwehr Piflas<br>www.feuerwehr-piflas.de</p>
<table class="meta"><tr><td>Version</td><td><b>{VER}</b> (WordPress)</td></tr><tr><td>Stand</td><td>{STAND}</td></tr><tr><td>Erstellt von</td><td>Korbinian</td></tr><tr><td>Referenz</td><td>{REF.group(1)} ({NTEST} Prüfungen), {REF.group(2).replace('Handbuch', 'Handbuch Mitgliederbereich')}</td></tr><tr><td>Status</td><td>Entwurf zur Abstimmung im Verein</td></tr></table>
<div class="foot">Feuerwehr Piflas e.V. · Gartenstraße 2 · 84030 Ergolding / Piflas · VR 1115 AG Landshut</div></section><!--/C-->
@@TOC@@<main>{html}</main></body></html>'''
head, rest = doc.split('<!--C-->'); cover, body = rest.split('<!--/C-->')
(T/'cover.html').write_text(head.replace('</style>','@page{margin:0}</style>') + cover + '</body></html>')
def koerper(seiten): (T/'body.html').write_text((head + body).replace('@@TOC@@', verzeichnis(seiten)))
koerper({})
def seitenzahlen():
    r = PdfReader(str(T/'body.pdf')); ziele = r.named_destinations; aus = {}
    for _, _, i in toc:
        z = ziele.get('/' + i) or ziele.get(i)
        if z is not None: aus[i] = r.get_destination_page_number(z) + 1
    assert len(aus) == len(toc), f'Seitenzahlen fehlen: {len(toc) - len(aus)}'
    return aus
async def run():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        await pg.goto((T/'cover.html').as_uri()); await pg.wait_for_timeout(300)
        await pg.pdf(path=str(T/'cover.pdf'), format='A4', print_background=True, prefer_css_page_size=True)
        await pg.goto((T/'body.html').as_uri()); await pg.wait_for_timeout(500)
        hdr = '<div style="font-family:sans-serif;font-size:7.5pt;color:#8a8d91;width:100%;padding:0 18mm;display:flex;justify-content:space-between"><span>Lastenheft Webpräsenz Feuerwehr Piflas</span><span>Version '+VER+' · '+STAND+'</span></div>'
        ftr = '<div style="font-family:sans-serif;font-size:7.5pt;color:#8a8d91;width:100%;padding:0 18mm;display:flex;justify-content:space-between"><span>Feuerwehr Piflas e.V.</span><span>Seite <span class="pageNumber"></span> von <span class="totalPages"></span></span></div>'
        # Zwei Durchgänge: erst drucken und die Seite jeder Überschrift lesen, dann mit Seitenzahlen im Verzeichnis
        for lauf in (1, 2):
            if lauf == 2:
                koerper(seitenzahlen()); await pg.reload(); await pg.wait_for_timeout(500)
            await pg.pdf(path=str(T/'body.pdf'), format='A4', print_background=True, display_header_footer=True, header_template=hdr, footer_template=ftr, prefer_css_page_size=True, tagged=True, outline=True)
        await b.close()
asyncio.run(run())
w = PdfWriter(); w.append(PdfReader(str(T/'cover.pdf'))); w.append(PdfReader(str(T/'body.pdf')))
w.add_metadata({'/Title':'Lastenheft & Umsetzungsplan – Webpräsenz Feuerwehr Piflas, Version '+VER,'/Author':'Korbinian, Feuerwehr Piflas e.V.','/Subject':'Lastenheft Website feuerwehr-piflas.de'})
OUT = L / f'Lastenheft-Feuerwehr-Piflas-v{VER}.pdf'
w.write(str(OUT)); print('PDF:', OUT)
