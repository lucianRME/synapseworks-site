"""Static RME Sync preview. Only the demo player needs JavaScript."""
from html import escape, unescape
import json

PRODUCT = "rme-sync/"
ASSETS = "/assets/products/sync/"


def catalog_entry(locale, copy, heading):
    soon, _, description, *_ = copy
    return (f'<article class="product-card"><h{heading} class="product-name">'
            f'<a href="{locale.path}{PRODUCT}"><bdi>RME Sync</bdi> · {soon}</a></h{heading}>'
            f'<p class="product-description">{description}</p></article>')


def page(locale, copy, demo, alternates, menu, rtl, origin):
    soon, title, lead, privacy, android, desktop, send, receive, automatic = copy
    direction = "rtl" if rtl else "ltr"
    code, home = locale.code, locale.path
    url = f"{origin}{home}{PRODUCT}"
    policy = f"{home}{PRODUCT}privacy/"
    image = origin + ASSETS + "share.jpg"
    heading = f"RME Sync – {title} | {soon}"
    description = f"{lead} {privacy}"
    schema = {
        "@context": "https://schema.org", "@type": "WebPage", "url": url,
        "name": unescape(heading), "description": unescape(description),
        "inLanguage": code, "image": image,
        "publisher": {"@type": "Organization", "name": "SynapseWorks", "url": origin + "/"},
        "about": {"@type": "SoftwareApplication", "name": "RME Sync",
                  "applicationCategory": "UtilitiesApplication", "operatingSystem": "Android",
                  "description": unescape(lead), "image": origin + ASSETS + "icon.svg"}
    }
    structured = json.dumps(schema, ensure_ascii=False).replace("<", r"\u003c")
    return f'''<!doctype html>
<html lang="{code}" dir="{direction}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{heading}</title>
  <meta name="description" content="{description}">
  <link rel="canonical" href="{url}">
{alternates}
  <meta name="robots" content="index,follow,max-image-preview:large">
  <meta name="theme-color" content="#e6f4eb">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="SynapseWorks">
  <meta property="og:title" content="{heading}">
  <meta property="og:description" content="{description}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{image}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="800">
  <meta property="og:image:alt" content="RME Sync · {title}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{heading}">
  <meta name="twitter:description" content="{description}">
  <meta name="twitter:image" content="{image}">
  <link rel="icon" href="{ASSETS}icon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="/styles.css?v=20261020-products-menu">
  <link rel="stylesheet" href="/site-shell.css?v=20261020-secondary">
  <link rel="stylesheet" href="/site-languages.css?v=2">
  <link rel="stylesheet" href="/rme-sync/preview.css">
  <script type="application/ld+json">{structured}</script>
  <script defer src="/site-languages.js?v=2"></script>
  <script defer src="/rme-sync/demo.js"></script>
</head>
<body class="site-shell sync">
  <header class="site-header site-header-languages">
    <a class="brand" href="{home}" lang="en" dir="ltr">SynapseWorks</a>
    <nav>
      <a href="{home}products/">{escape(locale.products)}</a>
      <a href="{policy}">{escape(locale.privacy)}</a>
      <a href="/support/" hreflang="en">{escape(locale.support)}</a>
    </nav>
{menu}
  </header>
  <main id="main-content">
    <section class="sync-hero" aria-labelledby="sync-name">
      <div class="sync-intro">
        <p class="soon">{soon}</p>
        <h1 id="sync-name" dir="ltr"><img src="{ASSETS}icon.svg" width="74" height="74" alt="">RME Sync</h1>
        <p class="sync-lead">{lead}</p>
        <p class="sync-trust">{privacy}</p>
        <a class="watch" id="watch" href="{ASSETS}transfer.mp4" hreflang="en">
          <svg width="20" height="20" viewBox="0 0 20 20" fill="currentColor" aria-hidden="true"><path d="M4 3a1 1 0 0 1 1.5-.86l12 7a1 1 0 0 1 0 1.72l-12 7A1 1 0 0 1 4 17Z"/></svg>
          <span>{demo}</span><bdi lang="en">0:20 · EN</bdi>
        </a>
      </div>
      <img class="sync-art" src="{ASSETS}coast.webp" srcset="{ASSETS}coast-small.webp 810w, {ASSETS}coast.webp 1536w"
           sizes="(max-width: 840px) 100vw, 56vw" width="1536" height="1024" fetchpriority="high" alt="">
    </section>
    <div class="platforms sync-wrap">
      <div>
        <svg viewBox="0 0 40 40" aria-hidden="true" width="40" height="40" fill="currentColor">
          <path d="M3 30a17 17 0 0 1 34 0Z"/><path d="M12 17 7 9m21 8 5-8" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/>
          <g fill="white"><circle cx="12" cy="23" r="1.7"/><circle cx="28" cy="23" r="1.7"/></g>
        </svg>
        <p><strong dir="ltr">Android</strong><span>{android}</span></p>
      </div>
      <div>
        <svg viewBox="0 0 40 40" aria-hidden="true" width="40" height="40" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round">
          <rect x="4" y="6" width="32" height="22" rx="3"/><path d="M20 28v6m-7 0h14"/>
        </svg>
        <p><strong dir="ltr">macOS · Windows · Linux</strong><span>{desktop}</span></p>
      </div>
    </div>
    <section class="sync-detail sync-wrap" aria-labelledby="features">
      <div class="screen">
        <div><img src="{ASSETS}preview.png" width="1080" height="1920" alt="RME Sync · Android · {title}" loading="lazy"></div>
      </div>
      <div class="sync-text">
        <h2 id="features">{title}</h2>
        <ol id="steps"><li>{send}</li><li>{receive}</li></ol>
        <div class="scan">
          <h3><a dir="ltr" href="{home}rme-pdf-scanner/">RME PDF Scanner <span aria-hidden="true">↗</span></a></h3>
          <p>{automatic}</p>
        </div>
      </div>
    </section>
  </main>
  <footer class="site-footer">
    <div class="site-container site-footer-layout">
      <p class="site-copyright"><a href="{home}" lang="en" dir="ltr">SynapseWorks</a></p>
      <nav class="site-footer-links">
        <a href="{policy}"><bdi>RME Sync</bdi> · {escape(locale.privacy)}</a>
        <a href="/support/" hreflang="en">{escape(locale.support)}</a>
      </nav>
    </div>
  </footer>
  <dialog id="player" aria-labelledby="movie-title">
    <div>
      <strong id="movie-title"><bdi lang="en">RME Sync · Android · Beta · EN</bdi></strong>
      <form method="dialog"><button autofocus aria-label="Close" lang="en">×</button></form>
    </div>
    <video controls playsinline preload="none" lang="en" aria-label="Receiving a file on Android" aria-describedby="steps"></video>
  </dialog>
</body>
</html>
'''
