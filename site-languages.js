const languageSwitcher = document.querySelector('.site-languages');

if (languageSwitcher) {
  const languageTrigger = languageSwitcher.querySelector('summary');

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
