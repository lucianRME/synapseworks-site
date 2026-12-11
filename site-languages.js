const languageSwitcher = document.querySelector('.site-languages');

if (languageSwitcher) {
  const languageTrigger = languageSwitcher.querySelector('summary');

  const options = [...languageSwitcher.querySelectorAll('a[hreflang]')];
  const preferenceKey = 'synapseworks.language';
  const fallback = languageSwitcher.hasAttribute('data-catalogue-language');
  const currentLanguage = document.documentElement.lang;
  let preferred;
  try {
    preferred = localStorage.getItem(preferenceKey);
  } catch {
    // All language links still work when browser storage is disabled.
  }

  function showPreference() {
    const option = options.find(link => link.hreflang === preferred);
    if (!option) return;
    if (fallback) {
      languageSwitcher.querySelector('bdi').textContent = option.textContent;
      for (const link of options) {
        if (link === option) link.setAttribute('aria-current', 'true');
        else link.removeAttribute('aria-current');
      }
    } else if (currentLanguage === 'en' && preferred !== 'en') {
      const alternate = [...document.querySelectorAll('link[rel="alternate"][hreflang]')]
        .find(link => link.hreflang === preferred);
      if (alternate) {
        const destination = new URL(location.href);
        destination.pathname = new URL(alternate.href).pathname;
        location.replace(destination.href);
      }
    }
  }

  languageSwitcher.addEventListener('click', event => {
    const option = event.target.closest('a[hreflang]');
    if (!option) return;
    if (!fallback) {
      const destination = new URL(option.href);
      destination.search = location.search;
      destination.hash = location.hash;
      option.href = destination.href;
    }
    preferred = option.hreflang;
    try {
      localStorage.setItem(preferenceKey, preferred);
    } catch {
      // Navigation uses the link even if storage is unavailable.
    }
  });

  showPreference();
  // Re-evaluate the choice after a back/forward restore or a change in another tab.
  function refreshPreference() {
    try {
      preferred = localStorage.getItem(preferenceKey);
      showPreference();
    } catch {
      // Private browsing can restrict access to saved preferences.
    }
  }
  window.addEventListener('pageshow', event => { if (event.persisted) refreshPreference(); });
  window.addEventListener('storage', event => { if (event.key === preferenceKey) refreshPreference(); });

  document.addEventListener('pointerdown', (event) => {
    if (!languageSwitcher.contains(event.target)) languageSwitcher.open = false;
  });

  languageSwitcher.addEventListener('keydown', (event) => {
    if (event.key === 'Escape' && languageSwitcher.open) {
      event.preventDefault();
      languageSwitcher.open = false;
      languageTrigger.focus();
    }
  });

  languageSwitcher.addEventListener('focusout', (event) => {
    if (event.relatedTarget && !languageSwitcher.contains(event.relatedTarget)) {
      languageSwitcher.open = false;
    }
  });

  document.querySelector('.products-menu')?.addEventListener('toggle', (event) => {
    if (event.currentTarget.open) languageSwitcher.open = false;
  });
}
