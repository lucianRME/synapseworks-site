"""Generate static homepages and update their language links and sitemap entries."""
from html import escape
from pathlib import Path
import re
import sys
from typing import NamedTuple

import scanner_pages as scanner

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = "https://synapseworks.org"
RTL = {"ar", "ckb", "fa", "he", "ug", "ur"}
PRODUCTS = (
    ("RME: Private PDF Scanner", "/rme-pdf-scanner/"),
    ("Submit Guard", "/products/submit-guard/"),
    ("Decision Register for Jira", "/apps/decision-register/"),
    ("Synapse for Jira", "/apps/synapse/"),
)


class Locale(NamedTuple):
    code: str
    name: str
    language: str
    products: str
    docs: str
    support: str
    privacy: str
    headline: str
    description: str
    scanner: str
    submit_guard: str
    decision_register: str
    synapse: str
    english_notice: str

    @property
    def path(self):
        return "/" if self.code == "en" else f"/{self.code.lower()}/"


def read_locales():
    lines = (ROOT / "locales/home.tsv").read_text().splitlines()
    locales = [Locale(*line.split("|")) for line in lines if line and not line.startswith("#")]
    if not locales or locales[0].code != "en":
        raise ValueError("The first language must be English.")
    if len({locale.path for locale in locales}) != len(locales):
        raise ValueError("Duplicate locale paths.")
    if any(not all(locale) or not re.fullmatch(r"[a-z]{2,3}(?:-[A-Za-z]{2,4})?", locale.code)
           for locale in locales):
        raise ValueError("Invalid locale or missing translation.")
    return locales


def alternate_links(locales, suffix=""):
    return "\n".join(
        ['  <link rel="alternate" hreflang="x-default" href="' + ORIGIN + '/' + suffix + '">']
        + [f'  <link rel="alternate" hreflang="{locale.code}" href="{ORIGIN}{locale.path}{suffix}">'
           for locale in locales]
    )


def language_switcher(current, locales, suffix=""):
    options = []
    for locale in locales:
        active = ' aria-current="page"' if locale == current else ""
        options.append(
            f'          <li><a href="{locale.path}{suffix}" lang="{locale.code}" hreflang="{locale.code}"'
            f' dir="auto"{active}>{escape(locale.name)}</a></li>'
        )
    return f'''    <details class="site-languages" id="languages">
      <summary><svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor"
          stroke-width="1.5" aria-hidden="true"><circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="4" ry="9"/><path d="M3 12h18"/></svg>
        <span class="language-label">{escape(current.language)} </span><bdi>{escape(current.name)}</bdi>
      </summary>
      <ul class="site-language-list">
{chr(10).join(options)}
      </ul>
    </details>'''


def localized_home(locale, locales, copy):
    code = locale.code
    direction = "rtl" if code in RTL else "ltr"
    title = f"SynapseWorks | {escape(locale.headline)}"
    description = escape(locale.description)
    cards = []
    for (name, destination), text in zip(PRODUCTS, locale[9:13], strict=True):
        link_language = "en"
        actions = ""
        if destination == "/" + scanner.PRODUCT:
            destination = locale.path + scanner.PRODUCT
            link_language = locale.code
            actions = (f'<div class="scanner-actions">{scanner.install_action(copy)} '
                       f'<a href="{destination}#demo">{copy.walkthrough}</a></div>')
        cards.append(f'''          <article class="product-card">
            <h3 class="product-name"><a href="{destination}" hreflang="{link_language}" lang="en" dir="ltr">{name}</a></h3>
            <p class="product-description">{escape(text)}</p>{actions}
          </article>''')
    return f'''<!DOCTYPE html>
<html lang="{code}" dir="{direction}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <link rel="canonical" href="{ORIGIN}{locale.path}">
{alternate_links(locales)}
  <meta property="og:site_name" content="SynapseWorks">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:url" content="{ORIGIN}{locale.path}">
  <meta property="og:image" content="{ORIGIN}/og.svg">
  <link rel="stylesheet" href="/styles.css?v=20261020-products-menu">
  <link rel="stylesheet" href="/suite.css?v=20261020-shell">
  <link rel="stylesheet" href="/site-shell.css?v=20261020-secondary">
  <link rel="stylesheet" href="/site-languages.css?v=1">
  <link rel="stylesheet" href="/scanner-demo.css">
  <script src="/site-languages.js?v=1" defer></script>
</head>
<body class="suite-page home-page site-shell localized-home">
  <header class="site-header site-header-languages">
    <a class="brand" href="{locale.path}" lang="en" dir="ltr">SynapseWorks</a>
    <nav>
      <a href="#products">{escape(locale.products)}</a>
      <a href="/docs/" hreflang="en">{escape(locale.docs)}</a>
      <a href="/support/" hreflang="en">{escape(locale.support)}</a>
    </nav>
{language_switcher(locale, locales)}
  </header>
  <main class="suite-main" id="main-content">
    <div class="suite-container">
      <section class="studio-hero" aria-labelledby="studio-heading">
        <h1 id="studio-heading">{escape(locale.headline)}</h1>
        <p class="lede">{description}</p>
        <div class="hero-actions"><a class="button" href="#products">{escape(locale.products)}</a></div>
      </section>
      <section class="suite-section" id="products" aria-labelledby="suite-heading">
        <div class="section-heading">
          <h2 id="suite-heading">{escape(locale.products)}</h2>
          <p>{escape(locale.english_notice)}</p>
        </div>
        <div class="product-grid">
{chr(10).join(cards)}
        </div>
      </section>
    </div>
  </main>
  <footer class="site-footer">
    <div class="site-container site-footer-layout">
      <p class="site-copyright"><a href="{locale.path}" lang="en" dir="ltr">SynapseWorks</a></p>
      <nav class="site-footer-links">
        <a href="/privacy/" hreflang="en">{escape(locale.privacy)}</a>
        <a href="/support/" hreflang="en">{escape(locale.support)}</a>
      </nav>
    </div>
  </footer>
</body>
</html>
'''


def update_block(document, name, content):
    start = f"<!-- BEGIN {name} -->"
    end = f"<!-- END {name} -->"
    if document.count(start) != 1 or document.count(end) != 1:
        raise ValueError(f"Expected exactly one {name} block.")
    before, remainder = document.split(start, 1)
    _, after = remainder.split(end, 1)
    return f"{before}{start}\n{content}\n  {end}{after}"


def output_files(locales):
    copies = scanner.load_copy()
    if set(copies) != {locale.code for locale in locales}:
        raise ValueError("Missing or unexpected Scanner locale.")
    english = ROOT / "index.html"
    html = update_block(english.read_text(), "language alternates", alternate_links(locales))
    yield english, update_block(html, "language switcher", language_switcher(locales[0], locales))
    sitemap = ROOT / "sitemap.xml"
    entries = "\n".join(f"  <url><loc>{ORIGIN}{locale.path}</loc></url>" for locale in locales[1:])
    entries += "\n" + "\n".join(
        f"  <url><loc>{ORIGIN}{locale.path}{scanner.PRODUCT}</loc></url>" for locale in locales[1:])
    entries += "\n" + "\n".join(f"  <url><loc>{ORIGIN}/ro/{slug}</loc></url>" for slug in scanner.GUIDES)
    yield sitemap, update_block(sitemap.read_text(), "localized homepages", entries)
    product_links = alternate_links(locales, scanner.PRODUCT)
    english_product = ROOT / scanner.PRODUCT / "index.html"
    product = update_block(english_product.read_text(), "scanner alternates", product_links)
    product = update_block(product, "scanner demo", scanner.demo(copies["en"]))
    yield english_product, update_block(product, "scanner languages", language_switcher(locales[0], locales, scanner.PRODUCT))
    romanian = next(locale for locale in locales if locale.code == "ro")
    guide_locales = [locales[0], romanian]
    for slug, (title, description, body) in scanner.GUIDES.items():
        links = alternate_links(guide_locales, slug)
        english_guide = ROOT / slug / "index.html"
        yield english_guide, update_block(english_guide.read_text(), "guide alternates", links)
        content = (f'<article class="scanner-guide"><a href="/ro/rme-pdf-scanner/">RME: Private PDF Scanner</a>'
                   f'<h1>{title}</h1><p>{description}</p>{body}{scanner.install_action(copies["ro"])}</article>')
        yield ROOT / "ro" / slug / "index.html", scanner.document(
            romanian, "/ro/" + slug, title, description, links,
            language_switcher(romanian, guide_locales, slug), content, False)
    for locale in locales[1:]:
        folder = ROOT / locale.path.strip("/")
        yield folder / "index.html", localized_home(locale, locales, copies[locale.code])
        yield folder / scanner.PRODUCT / "index.html", scanner.product_page(
            locale, copies[locale.code], product_links, language_switcher(locale, locales, scanner.PRODUCT),
            locale.code in RTL)


if __name__ == "__main__":
    check = "--check" in sys.argv
    dirty = []
    for path, content in output_files(read_locales()):
        if check:
            if not path.exists() or path.read_text() != content:
                dirty.append(str(path.relative_to(ROOT)))
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
    if dirty:
        sys.exit("Regenerate these files with python3 tools/render_localized_home.py: " + ", ".join(dirty))
