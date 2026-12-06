// Dependency-free unit checks; fake DOM, not a real browser.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const test = require('node:test');
const src = path.join(__dirname, '../src');
const code = fs.readFileSync(path.join(src, 'script.js'), 'utf8');
const dictionary = JSON.parse(fs.readFileSync(path.join(src, 'translations.js'), 'utf8').split('const translations =')[1].trim().replace(/;$/, ''));

function element(attrs = {}, textContent = '') {
  const node = { attrs: {...attrs}, textContent, hidden: false, listeners: {} };
  node.dataset = new Proxy({}, {
    get(_, key) { return node.attrs['data-' + key.replace(/[A-Z]/g, m => '-' + m.toLowerCase())]; },
    set(_, key, value) { node.attrs['data-' + key.replace(/[A-Z]/g, m => '-' + m.toLowerCase())] = value; return true; }
  });
  node.getAttribute = key => node.attrs[key];
  node.setAttribute = (key, value) => { node.attrs[key] = String(value); };
  node.addEventListener = (name, fn) => { node.listeners[name] = fn; };
  node.click = () => node.listeners.click?.();
  return node;
}

function setup({stored = {}, blocked = false, dictionaryMissing = false, missingKey = false, missingControl = false} = {}) {
  const root = element({'data-theme': 'dark'}); root.lang = 'en';
  const controls = element(); controls.hidden = true;
  const buttons = ['en','ru','kk'].map(l => element({'data-language': l}));
  const theme = element();
  const label = element({'data-i18n': 'themeDark'}, dictionary.en.themeDark);
  const heading = element({'data-i18n':'intro'}, dictionary.en.intro);
  const title = element({'data-i18n':'indexTitle'}, dictionary.en.indexTitle);
  const aria = element({'data-i18n-aria':'navLabel', 'aria-label':dictionary.en.navLabel});
  const meta = element({'data-i18n-content':'indexDescription', content:dictionary.en.indexDescription});
  const image = element({'data-i18n-alt':'name', alt:dictionary.en.name});
  const nodes = [...buttons,label,heading,title,aria,meta,image];
  const data = {...stored};
  const localStorage = {
    getItem(key) { if (blocked) throw Error('blocked'); return data[key] ?? null; },
    setItem(key,value) { if (blocked) throw Error('blocked'); data[key] = value; }
  };
  const document = {
    documentElement: root,
    querySelector: selector => selector === '.controls' ? controls : null,
    querySelectorAll: selector => nodes.filter(n => n.getAttribute(selector.slice(1,-1)) !== undefined),
    getElementById: id => id === 'theme-toggle' ? (missingControl ? null : theme) : id === 'theme-label' ? label : null
  };
  const context = {document, localStorage};
  if (!dictionaryMissing) {
    context.translations = structuredClone(dictionary);
    if (missingKey) delete context.translations.ru.intro;
  }
  vm.runInNewContext(code,context);
  return {root,controls,buttons,theme,label,heading,title,aria,meta,image,data};
}

test('language bindings, theme label and ARIA state stay synchronized', () => {
  const s=setup(); assert.equal(s.controls.hidden,false);
  s.theme.click(); assert.equal(s.root.dataset.theme,'light');
  for (const [i,l] of ['en','ru','kk'].entries()) {
    s.buttons[i].click(); const d=dictionary[l];
    assert.equal(s.root.lang,l); assert.equal(s.heading.textContent,d.intro);
    assert.equal(s.title.textContent,d.indexTitle); assert.equal(s.aria.attrs['aria-label'],d.navLabel);
    assert.equal(s.meta.attrs.content,d.indexDescription); assert.equal(s.image.attrs.alt,d.name);
    assert.equal(s.label.textContent,d.themeLight); assert.equal(s.theme.attrs['aria-pressed'],'false');
    assert.equal(s.root.dataset.theme,'light'); assert.equal(s.data['portfolio.language'],l);
    s.buttons.forEach((b,j)=>assert.equal(b.attrs['aria-pressed'],String(i===j)));
  }
  s.theme.click(); assert.equal(s.label.textContent,dictionary.kk.themeDark);
  assert.equal(s.data['portfolio.theme'],'dark');
});
test('stored preferences initialize the matching translated theme',()=>{
  const s=setup({stored:{'portfolio.language':'ru','portfolio.theme':'light'}});
  assert.equal(s.root.lang,'ru'); assert.equal(s.root.dataset.theme,'light');
  assert.equal(s.label.textContent,dictionary.ru.themeLight);
});
test('blocked storage and invalid preferences remain safe',()=>{
  const s=setup({blocked:true}); s.buttons[2].click(); s.theme.click();
  assert.equal(s.root.lang,'kk'); assert.equal(s.root.dataset.theme,'light');
  const v=setup({stored:{'portfolio.language':'x','portfolio.theme':'x'}});
  assert.equal(v.root.lang,'en'); assert.equal(v.root.dataset.theme,'dark');
});
test('absent locale key falls back to English',()=>{
  const s=setup({missingKey:true}); s.buttons[1].click();
  assert.equal(s.heading.textContent,dictionary.en.intro);
});
test('missing dictionary leaves English baseline and hidden controls intact',()=>{
  const s=setup({dictionaryMissing:true}); assert.equal(s.controls.hidden,true);
  assert.equal(s.root.lang,'en'); assert.equal(s.heading.textContent,dictionary.en.intro);
});
test('missing theme control prevents partial initialization without throwing',()=>{
  const s=setup({missingControl:true}); assert.equal(s.controls.hidden,true);
  assert.equal(s.root.lang,'en');
});
