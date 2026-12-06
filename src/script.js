/* Progressive enhancement: English HTML remains usable without JavaScript. */
(() => {
  'use strict';
  const root = document.documentElement;
  const languageButtons = document.querySelectorAll('[data-language]');
  const themeButton = document.getElementById('theme-toggle');
  const themeLabel = document.getElementById('theme-label');
  const languageKey = 'portfolio.language';
  const themeKey = 'portfolio.theme';
  const languages = ['en', 'ru', 'kk'];
  const themes = ['dark', 'light'];

  function readPreference(key, allowed, fallback) {
    try {
      const value = localStorage.getItem(key);
      return allowed.includes(value) ? value : fallback;
    } catch { return fallback; }
  }
  function savePreference(key, value) {
    try { localStorage.setItem(key, value); } catch { /* Keep current page state. */ }
  }
  let language = readPreference(languageKey, languages, 'en');
  let theme = readPreference(themeKey, themes, 'dark');
  function text(key) {
    return translations[language]?.[key] ?? translations.en[key] ?? null;
  }
  function translateNodes(selector, datasetKey, apply) {
    document.querySelectorAll(selector).forEach(node => {
      const value = text(node.dataset[datasetKey]);
      if (value !== null) apply(node, value);
    });
  }
  function updateTheme() {
    root.dataset.theme = theme;
    themeButton.setAttribute('aria-pressed', String(theme === 'dark'));
    themeLabel.dataset.i18n = theme === 'dark' ? 'themeDark' : 'themeLight';
    themeLabel.textContent = text(themeLabel.dataset.i18n);
  }
  function updateLanguage() {
    root.lang = language;
    translateNodes('[data-i18n]', 'i18n', (node, value) => { node.textContent = value; });
    translateNodes('[data-i18n-aria]', 'i18nAria', (node, value) => node.setAttribute('aria-label', value));
    translateNodes('[data-i18n-content]', 'i18nContent', (node, value) => node.setAttribute('content', value));
    translateNodes('[data-i18n-alt]', 'i18nAlt', (node, value) => node.setAttribute('alt', value));
    languageButtons.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.language === language)));
    updateTheme();
  }
  languageButtons.forEach(button => button.addEventListener('click', () => {
    if (!languages.includes(button.dataset.language)) return;
    language = button.dataset.language;
    updateLanguage();
    savePreference(languageKey, language);
  }));
  themeButton.addEventListener('click', () => {
    theme = theme === 'dark' ? 'light' : 'dark';
    updateTheme();
    savePreference(themeKey, theme);
  });
  updateLanguage();
  document.querySelector('.controls').hidden = false;
})();
