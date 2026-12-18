import test from 'node:test';
import assert from 'node:assert/strict';
import { existsSync, readFileSync } from 'node:fs';
import { runInNewContext } from 'node:vm';
import worker from '../worker.js';

const read = path => readFileSync(new URL('../' + path, import.meta.url), 'utf8');
const locales = read('locales/home.tsv').trim().split('\n').slice(1).map(row => row.split('|')[0]);
const base = 'https://synapseworks.org';
const prefix = lang => lang === 'en' ? '/' : '/' + lang.toLowerCase() + '/';
const products = ['rme-pdf-scanner/', 'rme-sync/', 'products/submit-guard/', 'apps/decision-register/', 'apps/synapse/', 'human-translator/'];
const routes = [...products, 'products/', 'products/browser-tools/', 'products/jira-apps/', 'donate/'];
const sitemap = read('sitemap.xml');

test('each product and directory has 49 distinct reciprocal language URLs and local navigation', () => {
  for (const locale of locales) {
    const home = read(prefix(locale).slice(1) + 'index.html');
    const catalogue = read(prefix(locale).slice(1) + 'products/index.html');
    for (const product of products) {
      for (const page of [home, catalogue]) assert.ok(page.includes('href="' + prefix(locale) + product + '"'));
    }
    for (const route of routes) {
      const path = prefix(locale) + route;
      const html = read(path.slice(1) + 'index.html');
      assert.ok(html.includes('lang="' + locale + '"'));
      assert.ok(html.includes('rel="canonical" href="' + base + path + '"'));
      assert.ok(sitemap.includes('<loc>' + base + path + '</loc>'));
      const menu = html.match(/<details class="site-languages"[\s\S]*?<\/details>/)[0];
      for (const other of locales) {
        const to = prefix(other) + route;
        assert.ok(menu.includes('href="' + to + '" lang="' + other + '"'), path + ' → ' + to);
        assert.ok(html.includes('hreflang="' + other + '" href="' + base + to + '"'));
      }
    }
  }
});

test('only homepages promote donations, with the same three destinations in every language', () => {
  const payments = /Tip the developer|\/donate\/|github\.com\/sponsors\/|paypal\.me\/|revolut\.me\//i;
  assert.doesNotMatch(sitemap, /rme-pdf-scanner\/donate/);
  for (const route of ['support/', 'faq/rme-pdf-scanner/', 'rme-pdf-scanner/privacy/']) {
    assert.doesNotMatch(read(route + 'index.html'), payments);
  }
  const methods = [
    'https://revolut.me/lirimie',
    'https://paypal.me/LucianIrimie',
    'https://github.com/sponsors/lucianRME',
  ];
  const rtl = new Set(['ar', 'ckb', 'fa', 'he', 'ug', 'ur']);
  const translations = read('locales/donate.tsv').trim().split('\n').slice(1);
  assert.equal(translations.length, locales.length);
  for (const row of translations) {
    const fields = row.split('|');
    const [locale, title] = fields;
    const donateLabel = fields.at(-1);
    const path = prefix(locale) + 'donate/';
    const html = read(path.slice(1) + 'index.html');
    const homeHeader = read(prefix(locale).slice(1) + 'index.html').split('</header>')[0];
    assert.ok(homeHeader.includes('<a href="' + path + '">' + donateLabel + '</a>'), path);
    for (const product of products) {
      assert.doesNotMatch(read(prefix(locale).slice(1) + product + 'index.html'), payments);
    }
    assert.doesNotMatch(html, /rme-pdf-scanner|Private PDF Scanner|\bRME\b/i);
    assert.ok(title.includes('SynapseWorks'));
    assert.ok(html.includes('href="/privacy/"'));
    assert.ok(html.includes('content="' + base + path + '"'));
    assert.ok(html.includes('<html lang="' + locale + '" dir="' + (rtl.has(locale) ? 'rtl' : 'ltr') + '">'));
    const [,, greeting, story, impact, byline, coffee, suggestion, card, paypal, once,
      github, frequency, optional, feedback] = fields;
    assert.equal(fields.length, 16, locale);
    assert.ok(html.includes('<title>' + title + ' | SynapseWorks</title>'), path);
    const main = html.split('<main class="suite-main">')[1].split('</main>')[0];
    const visible = main.replace(/<[^>]+>/g, '').replaceAll('&amp;', '&').replaceAll('&#x27;', "'");
    for (const text of [greeting, story, impact, byline, coffee, card, paypal, once, github, frequency, optional, feedback]) {
      assert.ok(visible.includes(text), path + ' → ' + text);
    }
    assert.ok(main.includes(suggestion.replace('{', '<strong>').replace('}', '</strong>')), path);
    assert.match(suggestion, /\{[^{}]*[5٥۵৫៥][^{}]*\}/u, path);
    assert.equal(main.match(/data-provider=/g)?.length, 3, path);
    assert.equal(main.match(/rel="noopener noreferrer"/g)?.length, 3, path);
    assert.ok(main.includes('href="/support/"'), path);
    assert.doesNotMatch(main, /<form|<script|<iframe|\{[^}]+\}/i);
    const links = [...html.matchAll(/class="donation-card" href="([^"]+)"/g)];
    assert.deepEqual(links.map(match => match[1]), methods);
  }
});

test('old scanner donation links permanently redirect to the same language and retain query strings', async () => {
  for (const locale of locales) {
    const old = prefix(locale) + 'rme-pdf-scanner/donate';
    assert.equal(existsSync(new URL('..' + old + '/index.html', import.meta.url)), false);
    for (const suffix of ['', '/', '/index.html']) {
      const query = '?ref=old&lang=' + locale;
      const response = await worker.fetch(new Request(base + old + suffix + query), {});
      assert.equal(response.status, 301);
      assert.equal(response.headers.get('Location'), base + prefix(locale) + 'donate/' + query);
    }
  }
});

function visit({ language = 'en', path = '/apps/synapse/?source=website#result', saved, blocked = false, fallback = false }) {
  const handlers = {};
  const labels = [['en', 'English'], ['ro', 'Română'], ['ar', 'العربية']];
  const options = labels.map(([hreflang, textContent]) => ({
    hreflang, textContent, href: base + prefix(hreflang) + 'apps/synapse/', setAttribute() {}, removeAttribute() {},
  }));
  const label = {};
  const menu = {
    querySelectorAll: () => options, querySelector: () => label, hasAttribute: () => fallback,
    addEventListener: (key, fn) => { handlers[key] = fn; },
  };
  const doc = { documentElement: { lang: language }, querySelector: sel => sel === '.site-languages' ? menu : null,
    querySelectorAll: () => options, addEventListener() {} };
  const url = new URL(path, base);
  let redirect;
  const storage = {
    getItem: () => { if (blocked) throw Error(); return saved; },
    setItem: (key, value) => { if (blocked) throw Error(); saved = value; },
  };
  runInNewContext(read('site-languages.js'), { document: doc, location: { href: url.href, search: url.search, hash: url.hash,
    replace: to => { redirect = to; } }, localStorage: storage, URL, window: { addEventListener() {} } });
  return { redirect, label, select(lang) { const option = options.find(o => o.hreflang === lang);
    handlers.click({ target: { closest: () => option } }); return { saved, href: option.href }; } };
}

test('explicit selection carries through a new visit and preserves the product, query and fragment', () => {
  const { saved, href } = visit({}).select('ro');
  assert.equal(saved, 'ro');
  assert.equal(href, base + '/ro/apps/synapse/?source=website#result');
  assert.equal(visit({ saved }).redirect, href);
  assert.equal(visit({ saved, language: 'ar', path: '/ar/apps/synapse/' }).redirect, undefined);
  const english = visit({ saved, language: 'ro', path: '/ro/apps/synapse/' }).select('en').saved;
  assert.equal(visit({ saved: english }).redirect, undefined);
});

test('English-only pages retain the preference, and restricted storage still permits normal navigation', () => {
  const auxiliary = visit({ saved: 'ro', fallback: true });
  assert.equal(auxiliary.redirect, undefined);
  assert.equal(auxiliary.label.textContent, 'Română');
  assert.equal(visit({ blocked: true }).select('ro').href, base + '/ro/apps/synapse/?source=website#result');
  assert.equal(visit({ saved: 'invalid' }).redirect, undefined);
});
