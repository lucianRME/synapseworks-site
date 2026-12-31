"""Static Scanner install links, walkthrough and Romanian guides."""
from html import escape
from pathlib import Path
from typing import NamedTuple

BASE = Path(__file__).resolve().parents[1]
SITE = "https://synapseworks.org"
PRODUCT = "rme-pdf-scanner/"
VERSION = "1.10.0"
RELEASE = f"https://github.com/lucianRME/rme-pdf-scanner/releases/tag/v{VERSION}"
ASSETS = "/assets/products/scanner-demo/"
PLAY = ("https://play.google.com/store/apps/details?id=org.synapseworks.pageharbor"
        "&amp;referrer=utm_source%3Dsynapseworks%26utm_medium%3Dwebsite%26utm_campaign%3Drme_1100")


class ScannerCopy(NamedTuple):
    install: str
    walkthrough: str
    scan: str
    review: str
    search: str
    sample: str
    highlight: str
    star: str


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


def romanian_launch():
    return """<section class="scanner-guide">
      <h2>Scanare profesională. Documentele tale rămân la tine.</h2>
      <p>Versiunea 1.10.0 este disponibilă pe GitHub. Actualizarea pentru Google Play a fost trimisă spre examinare. Pentru actualizări, folosește același canal de instalare.</p>
      <p>Scanează fără cont, reclame sau urmărire. RME nu solicită permisiunea INTERNET. Scanarea automată Google și componentele opționale pot folosi serviciile Google Play, care se pot conecta separat.</p>
      <div class="scanner-actions"><a href="/assets/products/scanner-110/review.png"><img src="/assets/products/scanner-110/review.webp" alt="Salvare directă din previzualizare, interfață în engleză" width="216" height="468" loading="lazy"></a>
      <a href="/assets/products/scanner-110/crop.png"><img src="/assets/products/scanner-110/crop.webp" alt="Patru colțuri și patru laturi reglabile" width="216" height="468" loading="lazy"></a></div>
      <h2>Mai mult loc pentru pagină</h2><p>După ce fotografiezi o singură pagină cu camera integrată, alege <strong>Salvează în RME</strong> și confirmă numele. Poți ajusta cele patru colțuri și cele patru laturi prin atingere, cu tastatura sau cu un cititor de ecran. Pentru un fișier separat, alege <strong>Exportă PDF</strong>.</p>
      <p>Îmbunătățirea automată păstrează mai bine detaliile deschise la culoare. OCR urmărește mai bine unele rânduri de prețuri. Compară sumele propuse cu bonul și corectează-le înainte de export.</p>
      <h2>Fișiere mai mici în anumite situații</h2><p>Într-un test pe zece pagini digitale, fișierele PDF obișnuite au ocupat în total cu 16,91% mai puțin spațiu după optimizare, fără pierderi suplimentare de imagine. La șase fotografii, dimensiunea nu a scăzut. Testele au comparat două versiuni în dezvoltare.</p>
      <p>În 34 de perechi de scanări ale unui ecran pe Galaxy S25 Ultra, timpul median până la salvarea PDF-ului de test a scăzut cu 21,6% față de 1.9.2. Am măsurat o versiune preliminară, pe un ecran, fără să constatăm o declanșare mai rapidă.</p>
      <p>În engleză · <a href="/rme-pdf-scanner/#difference">Compară imaginile</a> · <a href="/rme-pdf-scanner/performance/">Metodologie și limite</a> · <a href="/rme-pdf-scanner/vs-adobe-scan/">Adobe Scan</a> · <a href="/rme-pdf-scanner/vs-camscanner/">CamScanner</a></p></section>"""


def romanian_details():
    return """<section class="scanner-guide"><h2>Ce mai poți face cu o scanare</h2>
      <ul><li><strong>Scanări întrerupte.</strong> Activează opțiunea de recuperare a scanărilor neterminate pentru a putea relua o scanare de la ultima salvare automată pe acest telefon.</li>
        <li><strong>Acces rapid.</strong> Adaugă widgetul RME Scan pe ecranul de pornire pentru a scana documente, bonuri sau acte de identitate.</li>
        <li><strong>Cărți.</strong> Fotografiază cartea deschisă și separă cele două pagini.</li>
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
    scanner_policy = privacy_path == "/rme-pdf-scanner/privacy/"
    policy_locale = locale.code if scanner_policy else "en"
    policy_label = escape(locale.privacy) + ("" if scanner_policy else " (EN)")
    if scanner_policy:
        privacy_path = locale.path + privacy_path.lstrip("/")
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
    <a href="{locale.path}">SynapseWorks</a><a hreflang="{policy_locale}" href="{privacy_path}">{policy_label}</a>
  </div></footer>
</body></html>
'''


def product_page(locale, copy, alternates, menu, rtl):
    title = "RME: Private PDF Scanner"
    description = escape(locale.scanner)
    body = f'''    <section class="page-intro"><p class="eyebrow">Android</p>
      <h1>{title}</h1><p class="lede">{description}</p>
      <p class="scanner-release"><a href="{RELEASE}" hreflang="en"><bdi>RME {VERSION} · GitHub</bdi></a> {copy.highlight}</p>
      <div class="scanner-actions">{install_action(copy)} <a href="#demo">{copy.walkthrough}</a>
        <a class="scanner-star" href="https://github.com/lucianRME/rme-pdf-scanner" hreflang="en"><span aria-hidden="true">☆</span> {copy.star}</a>
        <a class="alternative-badge" href="https://alternativeto.net/software/rme-pdf-scanner/about/?utm_source=badge&amp;utm_medium=referral" hreflang="en" target="_blank" rel="noopener noreferrer"><img src="/assets/awards/alternativeto.svg" alt="RME: Private PDF Scanner · AlternativeTo" width="147" height="50"></a></div>
    </section>
{romanian_launch() if locale.code == "ro" else ""}
    {demo(copy)}
    {romanian_details() + guide_links() if locale.code == "ro" else ""}
    <div class="scanner-actions">
      <a href="/rme-pdf-scanner/" hreflang="en">RME: Private PDF Scanner (English)</a></div>'''
    image = "/assets/products/scanner-110/ro.png" if locale.code == "ro" else "/rme-pdf-scanner/og.png"
    return document(locale, locale.path + PRODUCT, title, description, alternates, menu, body, rtl, image=image)
