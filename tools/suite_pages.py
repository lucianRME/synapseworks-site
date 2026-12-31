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
                name = f"<bdi>{name} · GitHub {scanner_pages.VERSION}</bdi>"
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
    (title, greeting, story, impact, byline, coffee, suggestion, card, paypal, once,
     sponsor, cadence, optional, feedback, _) = copy
    # read_copy has already escaped all localized text. Braces mark the localized price.
    if greeting.count("Lucian") != 1 or not re.fullmatch(r"[^{}]*\{[^{}]+\}[^{}]*", suggestion):
        raise ValueError(f"Invalid donation greeting or amount for {locale.code}")
    greeting = greeting.replace("Lucian", "<em><bdi>Lucian</bdi></em>")
    suggestion = re.sub(r"\{([^{}]+)\}", r"<strong>\1</strong>", suggestion)
    methods = [
        ("revolut", "https://revolut.me/lirimie", "card", card, f'{once} · <bdi dir="ltr">Lucian I (@lirimie)</bdi>'),
        ("paypal", "https://paypal.me/LucianIrimie", "wallet", paypal, f'{once} · <bdi dir="ltr">@LucianIrimie</bdi>'),
        ("github", "https://github.com/sponsors/lucianRME", "heart", sponsor, cadence),
    ]
    cards = []
    for provider, url, icon, label, description in methods:
        cards.append(f'''          <li><a class="donation-card" href="{url}" data-provider="{provider}" target="_blank" rel="noopener noreferrer">
            <svg aria-hidden="true" width="24" height="24"><use href="#{icon}"/></svg>
            <span><strong>{label}</strong><small>{description}</small></span>
            <svg class="method-arrow" aria-hidden="true" width="18" height="18"><use href="#arrow"/></svg>
          </a></li>''')
    content = f'''    <div class="donation-page">
      <section class="donation-letter">
        <h1>{greeting}</h1>
        <p>{story}</p>
        <p>{impact}</p>
        <div class="donation-signature">
          <span aria-hidden="true" dir="ltr">LI</span>
          <div><strong><bdi>Lucian Irimie</bdi></strong><small>{byline}</small></div>
        </div>
      </section>
      <section class="donation-panel" aria-labelledby="coffee-heading">
        <div class="donation-title">
          <h2 id="coffee-heading">{coffee}</h2>
          <img src="/donate/coffee.svg" alt="" width="100" height="85">
        </div>
        <p class="donation-ask">{suggestion}</p>
        <ul class="donation-methods">
{chr(10).join(cards)}
        </ul>
        <p class="donation-note">{optional}</p>
      </section>
    </div>
    <p class="donation-feedback"><a href="/support/" hreflang="en">{feedback}</a></p>
    <svg width="0" height="0" aria-hidden="true" class="donation-icons"><defs>
      <symbol id="arrow" viewBox="0 0 24 24"><path d="M5 19 19 5M6 5h13v13" stroke="currentColor" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></symbol>
      <symbol id="card" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.7"><rect x="1.5" y="4.5" width="21" height="15" rx="3"/><path d="M2 9.5h20M5 15.5h6"/></g></symbol>
      <symbol id="wallet" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"><path d="M20 11V8H5a2 2 0 0 1 0-4h13v4M3 6v12a2 2 0 0 0 2 2h15v-4"/><path d="M22 11h-5a2.5 2.5 0 0 0 0 5h5z"/></g></symbol>
      <symbol id="heart" viewBox="0 0 24 24"><path d="M12 21C9 18 2 14 2 8.5 2 3 9 1 12 6.5 15 1 22 3 22 8.5 22 14 15 18 12 21Z" stroke="#ad4761" stroke-width="1.8" fill="#fff1f4"/></symbol>
    </defs></svg>'''
    return scanner_pages.document(
        locale, locale.path + DONATE, title, impact, alternates, menu, content, rtl,
        privacy_path="/privacy/", image="/og.svg", stylesheet="/donate/methods.css?v=2")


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
