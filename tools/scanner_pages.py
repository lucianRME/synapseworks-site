"""Static Scanner install links, walkthrough and Romanian guides."""
from html import escape
from pathlib import Path
from typing import NamedTuple

BASE = Path(__file__).resolve().parents[1]
SITE = "https://synapseworks.org"
PRODUCT = "rme-pdf-scanner/"
DONATE = PRODUCT + "donate/"
ASSETS = "/assets/products/scanner-demo/"
PLAY = ("https://play.google.com/store/apps/details?id=org.synapseworks.pageharbor"
        "&amp;utm_source=synapseworks&amp;utm_medium=website&amp;utm_campaign=rme_product")


class ScannerCopy(NamedTuple):
    install: str
    walkthrough: str
    scan: str
    review: str
    search: str
    sample: str


def load_copy():
    rows = (BASE / "locales/scanner.tsv").read_text().splitlines()
    result = {}
    for row in rows:
        if row and not row.startswith("#"):
            key, *values = row.split("|")
            if key in result or not all(values):
                raise ValueError(f"Invalid Scanner copy for {key}")
            result[key] = ScannerCopy(*map(escape, values))
    return result


def install_action(copy):
    return f'<a class="button" href="{PLAY}">{copy.install}</a>'


def demo(copy):
    steps = zip([copy.scan, copy.review, copy.search],
                ["table-source.webp", "table-readout.webp", "pdf-search.webp"],
                [(480, 1041), (480, 1041), (640, 480)], strict=True)
    items = []
    for index, (caption, image, (width, height)) in enumerate(steps, 1):
        items.append(f'''<li><h3>{index}. {caption}</h3>
          <a href="{ASSETS}{image}"><img src="{ASSETS}{image}" width="{width}" height="{height}"
              loading="lazy" decoding="async" alt="{caption}"></a></li>''')
    return f'''<section class="scan-demo" id="demo" aria-labelledby="demo-heading">
      <h2 id="demo-heading">{copy.walkthrough}</h2>
      <ol class="scan-steps">{chr(10).join(items)}</ol>
      <a class="sample" href="{ASSETS}sample.pdf">{copy.sample} (PDF)</a>
    </section>'''


GUIDES = {
    "offline-ocr-android/": (
        "Cum cauți un cuvânt într-un PDF scanat pe Android",
        "Transformă o scanare într-un PDF în care poți căuta, apoi verifică rezultatul în cititorul tău PDF.",
        """<ol>
          <li>Scanează o pagină sau importă o imagine clară în RME. Verifică dacă toate rândurile sunt vizibile.</li>
          <li>Rulează recunoașterea textului (OCR). Compară rezultatul cu scanarea și verifică în special cifrele, diacriticele și coloanele.</li>
          <li>În opțiunile pentru text, alege salvarea ca PDF cu text căutabil. Deschide fișierul exportat în cititorul PDF și caută un cuvânt de pe pagină.</li>
        </ol><p>În <a href="/assets/products/scanner-demo/sample.pdf">PDF-ul de exemplu</a>, caută <strong>BLUE BOOK</strong>. Textul apare pe rândul cu codul 0012.</p>
        <h2>Unde se face recunoașterea textului?</h2>
        <p>RME procesează textul pe telefon. Recunoașterea alfabetului latin este inclusă. Pentru unele alte sisteme de scriere, serviciile Google Play pot descărca mai întâi modelul necesar.</p>"""),
    "microsoft-lens-alternative-android/": (
        "Cum muți scanările din Microsoft Lens în RME pe Android",
        "Importă fișierele PDF și imaginile exportate din Microsoft Lens în biblioteca locală RME.",
        """<h2>Dacă poți deschide scanarea în Lens</h2>
        <ol><li>Deschide documentul și folosește opțiunea de partajare sau export PDF.</li>
          <li>Alege RME din meniul de partajare Android, dacă apare, sau salvează fișierul pe telefon.</li>
          <li>Verifică paginile în RME și confirmă importul.</li></ol>
        <h2>Dacă ai deja fișierele exportate</h2>
        <p>În RME, deschide instrumentul <strong>Move from another scanner</strong>, alege Microsoft Lens și selectează fișierele PDF sau imaginile din selectorul Android. Dacă fișierele sunt în OneDrive și acesta apare în selector, le poți alege de acolo.</p>
        <p>RME importă fișierele pe care le alegi. Albumele și organizarea din contul Lens nu se transferă automat. Păstrează fișierele originale până verifici numărul și ordinea paginilor importate.</p>"""),
}


def romanian_details():
    return """<section class="scanner-guide"><h2>Ce mai poți face cu o scanare</h2>
      <ul><li><strong>Cărți.</strong> Fotografiază cartea deschisă și separă cele două pagini.</li>
        <li><strong>Copii după acte.</strong> Așază fața și verso pe aceeași pagină și acoperă definitiv datele sensibile în copia pe care o trimiți.</li>
        <li><strong>Tabele.</strong> Verifică textul recunoscut și exportă tabelul în format CSV pentru a-l deschide într-o foaie de calcul.</li></ul>
      <h2>Ce rămâne pe telefon?</h2>
      <p>Biblioteca de documente și recunoașterea textului sunt locale. Poți scana fără cont RME. Tu alegi când exporți sau trimiți un fișier. Unele modele OCR opționale se descarcă prin serviciile Google Play înainte de prima utilizare.</p>
    </section>"""


def guide_links():
    return '<nav class="scanner-guide"><h2>Ghiduri pentru Android</h2><ul>' + ''.join(
        f'<li><a href="/ro/{path}">{title}</a></li>' for path, (title, _, _) in GUIDES.items()
    ) + '</ul></nav>'


def document(locale, path, title, description, alternates, header_menu, content, rtl,
             privacy_path="/rme-pdf-scanner/privacy/", image="/rme-pdf-scanner/og.png",
             stylesheet="/scanner-demo.css"):
    direction = "rtl" if rtl else "ltr"
    return f'''<!DOCTYPE html>
<html lang="{locale.code}" dir="{direction}">
<head>
  <meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} | SynapseWorks</title>
  <meta name="description" content="{description}">
  <link rel="canonical" href="{SITE}{path}">
{alternates}
  <meta property="og:title" content="{title}"><meta property="og:type" content="website">
  <meta property="og:description" content="{description}"><meta property="og:url" content="{SITE}{path}">
  <meta property="og:image" content="{SITE}{image}">
  <link rel="stylesheet" href="/styles.css"><link rel="stylesheet" href="/suite.css">
  <link rel="stylesheet" href="/site-shell.css"><link rel="stylesheet" href="/site-languages.css?v=1">
  <link rel="stylesheet" href="{stylesheet}"><script defer src="/site-languages.js?v=1"></script>
</head>
<body class="suite-page site-shell">
  <header class="site-header site-header-languages">
    <a class="brand" href="{locale.path}">SynapseWorks</a>
    <nav><a href="{locale.path}products/">{escape(locale.products)}</a><a href="/support/" hreflang="en">{escape(locale.support)}</a></nav>
{header_menu}
  </header>
  <main class="suite-main"><div class="suite-container">
{content}
  </div></main>
  <footer class="site-footer"><div class="site-container site-footer-layout">
    <a href="{locale.path}">SynapseWorks</a><a hreflang="en" href="{privacy_path}">{escape(locale.privacy)} (EN)</a>
  </div></footer>
</body></html>
'''


def donation_page(locale, copy, alternates, menu, rtl):
    title, intro, recurring, one_time, action, _ = copy
    methods = [
        ("GitHub Sponsors", "https://github.com/sponsors/lucianRME", "lucianRME", "heart", recurring),
        ("Revolut", "https://revolut.me/lirimie", "@lirimie", "wallet", one_time),
        ("PayPal", "https://paypal.me/LucianIrimie", "LucianIrimie", "credit-card", one_time),
    ]
    cards = []
    for name, url, handle, icon, description in methods:
        cards.append(f'''      <li><a class="donation-card" href="{url}" rel="noreferrer">
        <img class="method-icon" src="/assets/navigation/{icon}.svg" alt="" width="44" height="44">
        <h2><bdi>{name}</bdi></h2>
        <bdi class="method-handle" dir="ltr">{handle}</bdi>
        <p>{description}</p>
        <span class="method-action">{action} <span aria-hidden="true">↗</span></span>
      </a></li>''')
    content = f'''    <div class="donation-page">
      <div class="donation-intro">
        <a href="{locale.path}{PRODUCT}" lang="en" dir="ltr">RME: Private PDF Scanner</a>
        <h1>{title}</h1>
        <p>{intro}</p>
      </div>
      <ul class="donation-methods">
{chr(10).join(cards)}
      </ul>
    </div>'''
    return document(locale, locale.path + DONATE, title, intro, alternates, menu, content, rtl,
                    stylesheet="/rme-pdf-scanner/donate/methods.css?v=2")


def product_page(locale, copy, alternates, menu, rtl, donation_label):
    title = "RME: Private PDF Scanner"
    description = escape(locale.scanner)
    body = f'''    <section class="page-intro"><p class="eyebrow">Android</p>
      <h1>{title}</h1><p class="lede">{description}</p>
      <div class="scanner-actions">{install_action(copy)} <a href="#demo">{copy.walkthrough}</a></div>
    </section>
    {demo(copy)}
    {romanian_details() + guide_links() if locale.code == "ro" else ""}
    <div class="scanner-actions"><a href="{locale.path}{DONATE}">{donation_label}</a>
      <a href="/rme-pdf-scanner/" hreflang="en">RME: Private PDF Scanner (English)</a></div>'''
    return document(locale, locale.path + PRODUCT, title, description, alternates, menu, body, rtl)
