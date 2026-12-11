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
