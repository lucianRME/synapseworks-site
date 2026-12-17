import { readFileSync, statSync } from 'node:fs';
import { strict as assert } from 'node:assert';
import test from 'node:test';

const file = path => new URL('../' + path, import.meta.url);
const read = path => readFileSync(file(path), 'utf8');
const texts = read('locales/sync.tsv').trim().split('\n').slice(1);
const sitemap = read('sitemap.xml');

test('Sync previews identify pre-launch status, link local privacy pages and have complete metadata', () => {
  assert.equal(texts.length, 49);
  for (const row of texts) {
    const [code, soon, title, lead, , android, desktop] = row.split('|');
    const base = code === 'en' ? '/' : '/' + code.toLowerCase() + '/';
    const path = base + 'rme-sync/';
    const url = 'https://synapseworks.org' + path;
    const html = read(path.slice(1) + 'index.html');
    assert.equal(sitemap.split('<loc>' + url + '</loc>').length, 2, code);
    assert.ok(html.includes('href="' + path + 'privacy/"'), code);
    assert.ok(html.includes('href="' + base + 'rme-pdf-scanner/"'), code);
    assert.ok(html.includes('property="og:url" content="' + url + '"'), code);
    assert.ok(html.includes('content="summary_large_image"'), code);
    assert.ok(html.includes('hreflang="x-default" href="https://synapseworks.org/rme-sync/"'), code);
    assert.ok(html.includes('<span>' + android + '</span>') && html.includes('<span>' + desktop + '</span>'), code);
    const schema = JSON.parse(html.match(/<script type="application\/ld\+json">(.+?)<\/script>/)[1]);
    assert.equal(schema.url, url);
    assert.equal(schema.inLanguage, code);
    assert.equal(schema.about.description, lead);
    assert.ok(schema.name.includes(title) && schema.name.includes(soon));
    assert.doesNotMatch(html, /noindex|play\.google\.com|receive\.synapseworks|rme-sync\/download|TestFlight|App Store/i);
    assert.match(html, /<video controls playsinline preload="none"/);
    assert.ok(html.includes('href="/assets/products/sync/transfer.mp4"'));
  }
});

test('Local Sync artwork, product screenshot and video are packaged for the static host', () => {
  for (const name of ['icon.svg', 'coast.webp', 'coast-small.webp', 'share.jpg', 'preview.png', 'transfer.mp4']) {
    assert.ok(statSync(file('assets/products/sync/' + name)).size > 0, name);
  }
});
