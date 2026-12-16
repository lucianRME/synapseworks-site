"""Render translated product pages and directories from the site catalogue."""
from html import escape
import re

import scanner_pages

DONATE = "donate/"
CATALOGS = {"products/": (0, 1, 2, 3), "products/browser-tools/": (1,), "products/jira-apps/": (2, 3)}
STORES = (
    ("Chrome Web Store", "https://chromewebstore.google.com/detail/egplmjbdpaffiejoiihpgcndmlkbagjg"),
    ("Atlassian Marketplace", "https://marketplace.atlassian.com/apps/2445040497/decision-register-for-jira"),
    ("Atlassian Marketplace", "https://marketplace.atlassian.com/apps/1541498296/synapse-forge"),
)
DOCS = ("/privacy/submit-guard/", "https://synapseworks.gitbook.io/synapseworks-docs/decision-register/overview",
        "https://synapseworks.gitbook.io/synapseworks-docs/synapse/overview")


def read_copy(root, locales, filename="products.tsv", fields=4):
    rows = (root / "locales" / filename).read_text().splitlines()
    result = {}
    for row in rows:
        if row and not row.startswith("#"):
            key, *values = row.split("|")
            if len(values) != fields or not all(values) or key in result:
                raise ValueError(f"Invalid product translations for {key}")
            result[key] = list(map(escape, values))
    if set(result) != {locale.code for locale in locales}:
        raise ValueError("Missing or unexpected product languages")
    return result


def page(locale, slug, products, copy, alternates, menu, rtl):
    privacy = "/privacy/"
    image = "/og.svg"
    if slug in CATALOGS:
        qualifier = {"products/": "", "products/browser-tools/": " · Chrome", "products/jira-apps/": " · Jira"}[slug]
        title = escape(locale.products) + qualifier
        description = escape(locale.description)
        cards = []
        for index in CATALOGS[slug]:
            name, path = products[index]
            if path == "/" + scanner_pages.PRODUCT:
                name = f"<bdi>{name} {scanner_pages.VERSION}</bdi>"
            cards.append(f'<article class="product-card"><h2><a href="{locale.path}{path[1:]}">{name}</a></h2>'
                         f'<p>{escape(locale[9 + index])}</p></article>')
        content = f'<section class="page-intro"><h1>{title}</h1></section><div class="translated-catalog">{"".join(cards)}</div>'
        if slug == "products/":
            content += (f'<nav class="scanner-actions"><a href="{locale.path}products/browser-tools/">Chrome</a>'
                        f'<a href="{locale.path}products/jira-apps/">Jira</a></nav>')
    else:
        index = next(i for i, (_, path) in enumerate(products) if path == "/" + slug)
        title = products[index][0]
        description = escape(locale[9 + index])
        store, url = STORES[index - 1]
        details = copy[index - 1]
        if index > 1:
            details += "</p><p>" + copy[3]
        else:
            privacy = DOCS[0]
            image = "/assets/products/submit-guard-confirmation-960.webp"
        label = locale.privacy if index == 1 else locale.docs
        content = (f'<article class="page-intro"><h1 dir="ltr">{title}</h1><p class="lede">{description}</p>'
                   f'<p>{details}</p><div class="scanner-actions"><a class="button" href="{url}">{store}</a>'
                   f'<a href="{DOCS[index - 1]}" hreflang="en">{escape(label)} (EN)</a></div>')
        if index == 1:
            content += f'<img class="product-screenshot" src="{image}" width="960" height="600" alt="Submit Guard">'
        content += "</article>"
        related = "".join(f'<li><a href="{locale.path}{path[1:]}">{name}</a></li>'
                          for name, path in products if path != "/" + slug)
        content += f'<nav class="scanner-guide"><h2><a href="{locale.path}products/">{escape(locale.products)}</a></h2><ul>{related}</ul></nav>'
    return scanner_pages.document(locale, locale.path + slug, title, description, alternates, menu, content, rtl,
                                  privacy_path=privacy, image=image)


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
        <h1>{title}</h1>
        <p>{intro}</p>
      </div>
      <ul class="donation-methods">
{chr(10).join(cards)}
      </ul>
    </div>'''
    return scanner_pages.document(
        locale, locale.path + DONATE, title, intro, alternates, menu, content, rtl,
        privacy_path="/privacy/", image="/og.svg", stylesheet="/donate/methods.css?v=1")


def human_page(locale, copy, english, alternates, menu, rtl):
    description, choose, surprise, translate, share = copy
    # Keep one working phrasebook, with its stable IDs, fragment links and analytics controls.
    main = english.split('<main id="main-content">', 1)[1].split('</main>', 1)[0]
    main = re.sub(r'<h1 id="page-title">.*?</h1>.*?</p>', f'<h1 id="page-title" lang="en">Human Translator</h1>'
                  f'<p lang="{locale.code}" dir="auto">{description}</p>', main, count=1, flags=re.S)
    for old, new in (('Choose a phrase</label>', choose + '</label>'), ('Surprise me <span', surprise + ' <span'),
                     ('Translate the vibe <span', translate + ' <span'), ('Share result <span', share + ' <span')):
        main = main.replace(old, new)
    for match in ('<label for="phrase"', '<button id="surprise"', '<button class="translate-button"', '<button id="share"'):
        main = main.replace(match, match + f' lang="{locale.code}" dir="auto"')
    main = main.replace('href="/rme-pdf-scanner/?', f'href="{locale.path}rme-pdf-scanner/?')
    body = f'<div lang="en" dir="ltr">{main}</div>'
    html = scanner_pages.document(locale, locale.path + "human-translator/", "Human Translator", description,
                                  alternates, menu, body, rtl, privacy_path="/privacy/", image="/human-translator/social.png")
    return (html.replace('class="suite-page site-shell"', 'class="suite-page site-shell translator-page"')
            .replace('<main class="suite-main">', '<main class="suite-main" id="main-content">')
            .replace('</head>', '<meta name="referrer" content="no-referrer">\n'
                     '<link rel="stylesheet" href="/human-translator/translator.css?v=03">\n'
                     '<script type="module" src="/human-translator/app.mjs?v=05"></script>\n</head>'))
