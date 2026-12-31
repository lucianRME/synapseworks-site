"""Generate static homepages and update their language links and sitemap entries."""
from html import escape
from pathlib import Path
import re
import sys
from typing import NamedTuple

import scanner_pages as scanner
import suite_pages as suite
import sync_page as sync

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


def localized_home(locale, locales, copy, human_description, donate_label, sync_copy):
    code = locale.code
    direction = "rtl" if code in RTL else "ltr"
    title = f"SynapseWorks | {escape(locale.headline)}"
    description = escape(locale.description)
    cards = []
    for (name, destination), text in zip(PRODUCTS, locale[9:13], strict=True):
        link_language = locale.code
        destination = locale.path + destination[1:]
        actions = ""
        if destination == locale.path + scanner.PRODUCT:
            name = f"{name} · GitHub {scanner.VERSION}"
            actions = (f'<div class="scanner-actions">{scanner.install_action(copy)} '
                       f'<a href="{destination}#demo">{copy.walkthrough}</a></div>')
        cards.append(f'''          <article class="product-card">
            <h3 class="product-name"><a href="{destination}" hreflang="{link_language}" lang="en" dir="ltr">{name}</a></h3>
            <p class="product-description">{escape(text)}</p>{actions}
          </article>''')
    cards.insert(1, sync.catalog_entry(locale, sync_copy, 3))
    cards.append(f'<article class="product-card"><h3 class="product-name"><a href="{locale.path}human-translator/">'
                 f'Human Translator</a></h3><p class="product-description">{human_description}</p></article>')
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
      <a href="{locale.path}products/">{escape(locale.products)}</a>
      <a href="/docs/" hreflang="en">{escape(locale.docs)}</a>
      <a href="/support/" hreflang="en">{escape(locale.support)}</a>
      <a href="{locale.path}{suite.DONATE}">{donate_label}</a>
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


def primary_files(locales):
    details = suite.read_copy(ROOT, locales)
    sync_copy = suite.read_copy(ROOT, locales, "sync.tsv", fields=9)
    human = suite.read_copy(ROOT, locales, "human-translator.tsv", fields=5)
    donations = suite.read_copy(ROOT, locales, "donate.tsv", fields=15)
    english_tool = (ROOT / "human-translator/index.html").read_text()
    suite_slugs = [path[1:] for _, path in PRODUCTS[1:]] + list(suite.CATALOGS)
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
    entries += "".join(f"\n  <url><loc>{ORIGIN}{loc.path}{slug}</loc></url>" for loc in locales[1:] for slug in [*suite_slugs, "human-translator/"])
    entries += "".join(f"\n  <url><loc>{ORIGIN}{loc.path}{suite.DONATE}</loc></url>" for loc in locales[1:])
    entries += "".join(f"\n  <url><loc>{ORIGIN}{loc.path}{POLICY}</loc></url>" for loc in locales[1:])
    entries += "".join(f"\n  <url><loc>{ORIGIN}{loc.path}{SYNC_POLICY}</loc></url>" for loc in locales[1:])
    entries += "".join(f"\n  <url><loc>{ORIGIN}{loc.path}{sync.PRODUCT}</loc></url>" for loc in locales[1:])
    xml = update_block(sitemap.read_text(), "localized homepages", entries)
    for locale in locales:
        for slug in ("", scanner.PRODUCT, POLICY, "products/"):
            loc = f"<loc>{ORIGIN}{locale.path}{slug}</loc>"
            xml = xml.replace(loc + "</url>", loc + "<lastmod>2026-12-31</lastmod></url>")
    yield sitemap, xml
    product_links = alternate_links(locales, scanner.PRODUCT)
    sync_links = alternate_links(locales, sync.PRODUCT)
    for locale in locales:
        yield ROOT / locale.path.strip("/") / sync.PRODUCT / "index.html", sync.page(
            locale, sync_copy[locale.code], copies[locale.code].walkthrough, sync_links,
            language_switcher(locale, locales, sync.PRODUCT), locale.code in RTL, ORIGIN)
    donation_links = alternate_links(locales, suite.DONATE)
    for locale in locales:
        yield ROOT / locale.path.strip("/") / suite.DONATE / "index.html", suite.donation_page(
            locale, donations[locale.code], donation_links, language_switcher(locale, locales, suite.DONATE),
            locale.code in RTL)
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
        yield folder / "index.html", localized_home(
            locale, locales, copies[locale.code], human[locale.code][0], donations[locale.code][-1], sync_copy[locale.code])
        yield folder / "human-translator/index.html", suite.human_page(
            locale, human[locale.code], english_tool, alternate_links(locales, "human-translator/"),
            language_switcher(locale, locales, "human-translator/"), locale.code in RTL)
        for slug in suite_slugs:
            html = suite.page(
                locale, slug, PRODUCTS, details[locale.code], alternate_links(locales, slug),
                language_switcher(locale, locales, slug), locale.code in RTL)
            if slug == "products/":
                html = html.replace('</article>', '</article>' + sync.catalog_entry(locale, sync_copy[locale.code], 2), 1)
                card = (f'<article class="product-card"><h2><a href="{locale.path}human-translator/">Human Translator</a></h2>'
                        f'<p>{human[locale.code][0]}</p></article>')
                html = html.replace('</article></div>', '</article>' + card + '</div>', 1)
            yield folder / slug / "index.html", html
        yield folder / scanner.PRODUCT / "index.html", scanner.product_page(
            locale, copies[locale.code], product_links, language_switcher(locale, locales, scanner.PRODUCT),
            locale.code in RTL)


def header_block(html, name, content, before):
    if f"<!-- BEGIN {name} -->" not in html:
        if before not in html:
            raise ValueError(f"Missing insertion point {before}")
        html = html.replace(before, f"<!-- BEGIN {name} --><!-- END {name} -->\n  " + before, 1)
    return update_block(html, name, content)


POLICY = "rme-pdf-scanner/privacy/"


def localized_policies(locales, english):
    # A concise notice in the reader's language, with all original technical
    # and website terms available inline even if scripts are disabled.
    sections = english.split('<article class="reading-copy">', 1)[1].split('</article>', 1)[0]
    rows = (ROOT / "locales/scanner-privacy.tsv").read_text().splitlines()
    notices = {}
    for row in rows:
        code, documents, filing, sdk = row.split("|")
        if code in notices or "RME Sync" not in filing or "ML Kit" not in sdk or "Google Play" not in sdk:
            raise ValueError(f"Check privacy translations for {code}")
        notices[code] = [escape(text) for text in (documents, filing, sdk)]
    if set(notices) != {loc.code for loc in locales[1:]}:
        raise ValueError("Check Scanner policy language coverage")
    for loc in locales[1:]:
        title = f"{escape(loc.privacy)} · RME: Private PDF Scanner"
        paragraphs = "".join(f"<p>{text}</p>" for text in notices[loc.code])
        body = f"""<article class="scanner-guide" style="overflow-wrap:anywhere">
      <a href="{loc.path}rme-pdf-scanner/">RME: Private PDF Scanner</a>
      <h1>{escape(loc.privacy)}</h1>
      <p><bdi>SynapseWorks · Android · {scanner.VERSION} · 2026-12-30</bdi></p>
      {paragraphs}
      <p><a href="mailto:privacy@synapseworks.org">privacy@synapseworks.org</a></p>
      <p>{escape(loc.english_notice)}</p>
      <div lang="en" dir="ltr">
        <h2><a href="/{POLICY}">Full privacy policy in English</a></h2>
        {sections.strip()}
      </div>
    </article>"""
        yield ROOT / loc.path.strip("/") / POLICY / "index.html", scanner.document(
            loc, loc.path + POLICY, title, notices[loc.code][0], alternate_links(locales, POLICY),
            language_switcher(loc, locales, POLICY), body, loc.code in RTL, privacy_path="/privacy/")


SYNC_POLICY = "rme-sync/privacy/"


def sync_policies(locales):
    """Provide the same complete, script-independent English policy in every locale."""
    sections = (ROOT / "locales/sync-privacy.en.html").read_text().strip()
    summaries = suite.read_copy(ROOT, locales[1:], "sync-privacy.tsv", fields=3)
    links = alternate_links(locales, SYNC_POLICY)
    for loc in locales:
        english = loc.code == "en"
        title = "RME Sync Privacy Policy" if english else f"{escape(loc.privacy)} · RME Sync"
        description = "How RME Sync for Android handles transfers, pairing, folder access, automatic filing and deletion."
        summary = ""
        if not english:
            description = summaries[loc.code][0]
            paragraphs = "\n".join(f"      <p>{text}</p>" for text in summaries[loc.code])
            summary = f"""{paragraphs}
      <p><a href="mailto:privacy@synapseworks.org" dir="ltr">privacy@synapseworks.org</a></p>
      <p>{escape(loc.english_notice)}</p>
      <h2 lang="en" dir="ltr"><a href="/{SYNC_POLICY}" hreflang="en">Full privacy policy in English</a></h2>"""
        body = f"""<article class="scanner-guide" style="overflow-wrap:anywhere">
      <h1>{title}</h1>
      <p><bdi>SynapseWorks · Android · 1.0.0 · <time datetime="2026-12-16">2026-12-16</time></bdi></p>
{summary}
      <div lang="en" dir="ltr" id="sync-policy">
{sections}
      </div>
    </article>"""
        yield ROOT / loc.path.strip("/") / SYNC_POLICY / "index.html", scanner.document(
            loc, loc.path + SYNC_POLICY, title, description, links,
            language_switcher(loc, locales, SYNC_POLICY), body, loc.code in RTL,
            privacy_path="/privacy/", image="/og.svg")


def output_files(locales):
    files = dict(primary_files(locales))
    files.update(sync_policies(locales))
    files.update(localized_policies(locales, (ROOT / POLICY / "index.html").read_text()))
    suite_slugs = {path[1:] for _, path in PRODUCTS[1:]} | set(suite.CATALOGS)
    sitemap = files[ROOT / "sitemap.xml"].split("<!-- BEGIN localized homepages -->")[0]
    slugs = re.findall(r"<loc>https://synapseworks.org/([^<]*)</loc>", sitemap)
    for slug in [*slugs, "docs/decision-register/"]:
        path = ROOT / slug / "index.html"
        html = files.get(path) or path.read_text()
        if 'id="languages"' in html and "<!-- BEGIN suite languages -->" not in html:
            continue
        if slug in suite_slugs or slug in {"human-translator/", POLICY}:
            html = header_block(html, "suite alternates", alternate_links(locales, slug), "</head>")
            menu = language_switcher(locales[0], locales, slug)
        elif slug in scanner.GUIDES:
            guide_locales = [loc for loc in locales if loc.code in {"en", "ro"}]
            menu = language_switcher(locales[0], guide_locales, slug)
        else:
            menu = language_switcher(locales[0], locales, "products/").replace(
                '<ul class="site-language-list">', '<ul class="site-language-list" aria-label="Product catalogue language">'
            ).replace('aria-current="page"', 'data-default-language="en"').replace(
                'id="languages"', 'id="languages" data-catalogue-language').replace(
                '<span class="language-label">Language ', '<span class="language-label">Product catalogue language ').replace(
                '</span><bdi>', '</span>Products · <bdi>')
        html = html.replace('<header class="site-header">', '<header class="site-header site-header-languages">')
        html = header_block(html, "suite languages", menu, "</header>")
        if '/site-languages.js?' not in html:
            html = html.replace("</head>", '  <link rel="stylesheet" href="/site-languages.css?v=2">\n'
                                '  <script defer src="/site-languages.js?v=2"></script>\n</head>')
        files[path] = html
    for path, content in files.items():
        yield path, content.replace("site-languages.js?v=1", "site-languages.js?v=2").replace(
            "site-languages.css?v=1", "site-languages.css?v=2")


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
