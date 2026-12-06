/* Progressive enhancement: English HTML remains usable without JavaScript. */
(() => {
  'use strict';

  const root = document.documentElement;
  const controls = document.querySelector('.controls');
  const languageButtons = document.querySelectorAll('[data-language]');
  const themeButton = document.getElementById('theme-toggle');
  const themeLabel = document.getElementById('theme-label');

  // Leave the native English page usable if the enhancement cannot initialize.
  if (!controls || !themeButton || !themeLabel ||
      typeof translations === 'undefined' || !translations?.en) return;

  const LANGUAGE_KEY = 'portfolio.language';
  const THEME_KEY = 'portfolio.theme';
  const languages = ['en', 'ru', 'kk'];
  const themes = ['dark', 'light'];
  const bindings = [
    ['data-i18n', null],
    ['data-i18n-aria', 'aria-label'],
    ['data-i18n-content', 'content'],
    ['data-i18n-alt', 'alt']
  ];

  function readPreference(key, allowed, fallback) {
    try {
      const value = localStorage.getItem(key);
      return allowed.includes(value) ? value : fallback;
    } catch {
      return fallback;
    }
  }

  function savePreference(key, value) {
    try {
      localStorage.setItem(key, value);
    } catch {
      // Keep the selection in memory when browser storage is unavailable.
    }
  }

  let language = readPreference(LANGUAGE_KEY, languages, 'en');
  let theme = readPreference(THEME_KEY, themes, 'dark');

  function text(key) {
    return translations[language]?.[key] ?? translations.en[key] ?? null;
  }

  function setPressed(button, pressed) {
    button.setAttribute('aria-pressed', String(pressed));
  }

  function translateNodes() {
    for (const [source, target] of bindings) {
      document.querySelectorAll(`[${source}]`).forEach(node => {
        const value = text(node.getAttribute(source));
        if (value === null) return;
        // Translate only text and the explicitly allowed attributes.
        if (target === null) node.textContent = value;
        else node.setAttribute(target, value);
      });
    }
  }

  function updateTheme() {
    root.dataset.theme = theme;
    setPressed(themeButton, theme === 'dark');
    const labelKey = theme === 'dark' ? 'themeDark' : 'themeLight';
    themeLabel.dataset.i18n = labelKey;
    themeLabel.textContent = text(labelKey);
  }

  function updateLanguage() {
    root.lang = language;
    translateNodes();
    languageButtons.forEach(button => {
      setPressed(button, button.dataset.language === language);
    });
  }

  languageButtons.forEach(button => button.addEventListener('click', () => {
    const next = button.dataset.language;
    if (!languages.includes(next) || !translations[next]) return;
    language = next;
    updateLanguage();
    savePreference(LANGUAGE_KEY, language);
  }));

  themeButton.addEventListener('click', () => {
    theme = theme === 'dark' ? 'light' : 'dark';
    updateTheme();
    savePreference(THEME_KEY, theme);
  });

  // Set the theme's translation key before translating the initial page.
  if (!translations[language]) language = 'en';
  updateTheme();
  updateLanguage();
  controls.hidden = false;
})();
