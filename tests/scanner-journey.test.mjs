import { readFileSync, existsSync } from 'node:fs';
import assert from 'node:assert/strict';
import test from 'node:test';

const root = new URL('../', import.meta.url);
const read = path => readFileSync(new URL(path, root), 'utf8');
const locales = read('locales/home.tsv').trim().split('\n').slice(1).map(row => row.split('|')[0]);
const sitemap = read('sitemap.xml');

test('each Scanner page offers the Android app and the same searchable sample', () => {
  for (const locale of locales) {
    const prefix = locale === 'en' ? '' : locale.toLowerCase() + '/';
    const path = prefix + 'rme-pdf-scanner/';
    const page = read(path + 'index.html');
    assert.ok(read(prefix + 'index.html').includes('play.google.com/store/apps/details?id=org.synapseworks.pageharbor'));
    assert.ok(page.includes('play.google.com/store/apps/details?id=org.synapseworks.pageharbor'));
    assert.ok(page.includes('<link rel="canonical" href="https://synapseworks.org/' + path + '">'));
    assert.ok(sitemap.includes('<loc>https://synapseworks.org/' + path + '</loc>'));
    assert.equal([...page.matchAll(/<link rel="alternate" hreflang=/g)].length, 50);
    for (const asset of ['sample.pdf', 'table-source.webp', 'table-readout.webp', 'pdf-search.webp']) {
      const file = 'assets/products/scanner-demo/' + asset;
      assert.ok(page.includes('/' + file));
      assert.ok(existsSync(new URL(file, root)));
    }
  }
});

test('the Romanian Scanner walkthrough links both guides and the editable homepage source regenerates them', () => {
  const page = read('ro/rme-pdf-scanner/index.html');
  for (const slug of ['offline-ocr-android', 'microsoft-lens-alternative-android']) {
    const path = 'ro/' + slug + '/';
    assert.ok(page.includes('href="/' + path + '"'));
    assert.ok(read(path + 'index.html').includes('hreflang="en" href="https://synapseworks.org/' + slug + '/"'));
    assert.ok(sitemap.includes('<loc>https://synapseworks.org/' + path + '</loc>'));
  }
});

test('all Scanner, homepage and catalogue versions agree with the release notes', () => {
  const product = read('rme-pdf-scanner/index.html');
  const app = JSON.parse(product.match(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/)[1]);
  assert.match(app.softwareVersion, /^\d+\.\d+\.\d+$/);
  assert.equal(app.releaseNotes, 'https://github.com/lucianRME/rme-pdf-scanner/releases/tag/v' + app.softwareVersion);
  for (const locale of locales) {
    const prefix = locale === 'en' ? '' : locale.toLowerCase() + '/';
    for (const route of ['', 'products/', 'rme-pdf-scanner/']) {
      const file = prefix + route + 'index.html';
      const page = read(file);
      assert.ok(page.includes(app.softwareVersion), file);
      if (route === 'rme-pdf-scanner/') {
        assert.ok(page.includes('href="' + app.releaseNotes + '"'), file);
        if (locale !== 'en') assert.match(page, /class="scanner-release">.*<\/a> [^<]+<\/p>/);
      }
    }
  }
});

test('each linked Scanner answer exists in its category and FAQ counts agree', () => {
  const page = read('faq/rme-pdf-scanner/index.html');
  const counts = new Map([...page.matchAll(/data-category-link="([^"]+)".*?class="category-count">(\d+)/g)]
    .map(([, category, count]) => [category, Number(count)]));
  const links = new Set();
  for (const [, category, content] of page.matchAll(/class="faq-category" data-category="([^"]+)"[^>]*>([\s\S]*?)<\/section>/g)) {
    const items = [...content.matchAll(/<details id="([^"]+)" class="faq-item">/g)];
    assert.equal(items.length, counts.get(category), category);
    for (const [, id] of items) links.add('?category=' + category + '#' + id);
  }
  assert.equal(links.size, counts.get('all'));
  for (const [, anchor] of read('rme-pdf-scanner/index.html').matchAll(/href="\/faq\/rme-pdf-scanner\/(\?[^"]+)"/g)) {
    assert.ok(links.has(anchor), anchor);
  }
});

test('each Scanner page offers one localized link to star the source repository', () => {
  const labels = new Map(read('locales/scanner.tsv').trim().split('\n').slice(1).map(row => {
    const fields = row.split('|');
    return [fields[0], fields.at(-1)];
  }));
  for (const locale of locales) {
    const prefix = locale === 'en' ? '' : locale.toLowerCase() + '/';
    const page = read(prefix + 'rme-pdf-scanner/index.html');
    const links = [...page.matchAll(/<a [^>]*href="https:\/\/github\.com\/lucianRME\/rme-pdf-scanner"[^>]*><span aria-hidden="true">☆<\/span> ([^<]+)<\/a>/g)];
    assert.deepEqual(links.map(match => match[1]), [labels.get(locale)], locale);
  }
});

test('each Scanner page links the local AlternativeTo badge once before the demo', () => {
  const badge = 'assets/awards/alternativeto.svg';
  assert.ok(existsSync(new URL(badge, root)));
  for (const locale of locales) {
    const prefix = locale === 'en' ? '' : locale.toLowerCase() + '/';
    const page = read(prefix + 'rme-pdf-scanner/index.html');
    assert.equal(page.split('https://alternativeto.net/software/rme-pdf-scanner/about/').length, 2, locale);
    assert.ok(page.split('id="demo"')[0].includes('src="/' + badge + '"'), locale);
  }
});

test('scanner comparisons remain readable without scripts and preserve the scoring limits', () => {
  const product = read('rme-pdf-scanner/index.html');
  assert.equal((product.match(/class="example /g) || []).length, 8);
  assert.equal((product.match(/type="range"/g) || []).length, 8);
  for (const match of product.matchAll(/(?:src|href)="\/(assets\/products\/scanner-110\/[^"]+)"/g)) {
    assert.ok(existsSync(new URL(match[1], root)), match[1]);
  }
  const titles = new Set();
  for (const name of ['performance', 'alternatives', 'vs-adobe-scan', 'vs-camscanner']) {
    const route = '/rme-pdf-scanner/' + name + '/';
    const page = read(route.slice(1) + 'index.html');
    titles.add(page.match(/<title>(.+?)<\/title>/)[1]);
    assert.ok(product.includes('href="' + route + '"'));
    assert.ok(sitemap.includes('<loc>https://synapseworks.org' + route + '</loc>'));
    assert.ok(page.includes('rel="canonical" href="https://synapseworks.org' + route + '"'));
    const schema = JSON.parse(page.match(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/)[1]);
    assert.equal(schema.itemListElement.at(-1).item, 'https://synapseworks.org' + route);
    if (name.startsWith('vs-')) {
      assert.match(page, /326\/440/);
      assert.match(page, /external OCR reader/);
      assert.match(page, /thumbnail/);
    }
  }
  assert.equal(titles.size, 4);
});
