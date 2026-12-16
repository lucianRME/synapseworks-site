import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const read = path => readFileSync(new URL('../' + path, import.meta.url), 'utf8');
const locales = read('locales/home.tsv').trim().split('\n').slice(1).map(row => row.split('|')[0]);
const rtl = new Set(['ar', 'ckb', 'fa', 'he', 'ug', 'ur']);
const policy = read('locales/sync-privacy.en.html').trim();
const link = lang => (lang === 'en' ? '/' : '/' + lang.toLowerCase() + '/') + 'rme-sync/privacy/';
const url = lang => 'https://synapseworks.org' + link(lang);

test('Sync privacy pages include an accessible full notice and localized introductions', () => {
  const summaries = new Set();
  for (const lang of locales) {
    const html = read(link(lang).slice(1) + 'index.html');
    assert.ok(html.includes('<html lang="' + lang + '" dir="' + (rtl.has(lang) ? 'rtl' : 'ltr') + '">'));
    assert.equal(html.split(policy).length, 2);
    assert.ok(html.includes('<div lang="en" dir="ltr" id="sync-policy">'));
    assert.ok(html.includes('mailto:privacy@synapseworks.org'));
    assert.equal(html.match(/<h1>/g)?.length, 1);
    assert.doesNotMatch(html, /\/donate\/|Sync Premium|rme-sync\/download|Draft for publisher|receive\.synapseworks/);
    if (lang !== 'en') {
      const intro = html.split('</time></bdi></p>')[1].split('mailto:')[0];
      assert.ok(intro.includes('RME Sync') && intro.includes('RME PDF Scanner'), lang);
      assert.equal(intro.match(/<p>[^<]+<\/p>/g)?.length, 3, lang);
      summaries.add(intro);
    }
  }
  assert.equal(summaries.size, 48);
  assert.ok(read('privacy/index.html').includes('href="/rme-sync/privacy/"'));
});

test('Sync sitemap, canonical URLs, alternates and 49-language selector agree', () => {
  const sitemap = read('sitemap.xml');
  for (const lang of locales) {
    const html = read(link(lang).slice(1) + 'index.html');
    assert.equal(sitemap.split('<loc>' + url(lang) + '</loc>').length, 2);
    assert.ok(html.includes('rel="canonical" href="' + url(lang) + '"'));
    assert.ok(html.includes('hreflang="x-default" href="' + url('en') + '"'));
    assert.equal(html.match(/aria-current="page"/g)?.length, 1);
    for (const dest of locales) {
      assert.ok(html.includes('hreflang="' + dest + '" href="' + url(dest) + '"'));
      assert.ok(html.includes('href="' + link(dest) + '" lang="' + dest + '"'));
    }
  }
});
