import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import test from 'node:test';

const site = 'https://synapseworks.org';
const read = (path) => readFileSync(new URL('../' + path, import.meta.url), 'utf8');
const locales = read('locales/home.tsv').trim().split('\n').slice(1).map((line) => line.split('|')[0]);
const route = (code) => code === 'en' ? '/' : '/' + code.toLowerCase() + '/';

test('localized homepages match their source translations', () => {
  execFileSync('python3', ['tools/render_localized_home.py', '--check'], {
    cwd: new URL('../', import.meta.url),
  });
});

test('each locale is crawlable and has the complete reciprocal language menu', () => {
  assert.equal(locales.length, 49);
  const sitemap = read('sitemap.xml');
  const expectedAlternates = new Map([
    ['x-default', site + '/'],
    ...locales.map((locale) => [locale, site + route(locale)]),
  ]);
  for (const locale of locales) {
    const path = route(locale);
    const html = read(path.slice(1) + 'index.html');
    assert.ok(html.includes('<html lang="' + locale + '"'), locale);
    assert.ok(sitemap.includes('<loc>' + site + path + '</loc>'), locale);
    assert.ok(html.includes('<link rel="canonical" href="' + site + path + '">'), locale);
    const alternates = [...html.matchAll(/<link rel="alternate" hreflang="([^"]+)" href="([^"]+)">/g)];
    assert.equal(alternates.length, expectedAlternates.size, locale);
    assert.deepEqual(new Map(alternates.map((match) => match.slice(1))), expectedAlternates, locale);
    const menu = html.match(/<details class="site-languages"[\s\S]*?<\/details>/)[0];
    assert.equal([...menu.matchAll(/<li><a href="/g)].length, locales.length, locale);
    assert.ok(menu.includes('href="' + path + '" lang="' + locale + '" hreflang="' + locale + '" dir="auto" aria-current="page"'));
    assert.doesNotMatch(html, /name="robots"[^>]+noindex/i);
  }
});
