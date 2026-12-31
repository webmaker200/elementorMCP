// node behave.js <url> <part 0-3 = hover quarter | rest> [checkbox.png] : hover effects, FAQ, checkbox, in-page links, link list, errors. Never submits the form.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1440, height: 900 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 120)));
  for (let i = 0; i < 5; i++) { await p.goto(process.argv[2], { waitUntil: 'load', timeout: 25000 }).catch(() => {}); if (await p.$('[data-oph=page]')) break; await p.waitForTimeout(1500) }
  await p.waitForTimeout(800);
  const R = '[data-oph=page] ';
  const st = (e) => e.evaluate(x => { const s = getComputedStyle(x), a = getComputedStyle(x, '::after'); return [s.transform, s.boxShadow.slice(0, 60), s.backgroundColor, s.color, s.textDecorationColor, s.borderColor, a.transform, a.backgroundPosition].join('|') });
  const part = process.argv[3];
  if (part !== 'rest') {
  await p.addStyleTag({ content: 'html{scroll-behavior:auto!important}' });
  let list = await p.$$(R + 'a, ' + R + 'button, ' + R + 'summary, ' + R + 'div.e-con'); list = list.filter((_, i) => i % 4 == part); let hov = 0, nob = [];
  for (const e of list) {
    const inf = await e.evaluate(x => { const s = getComputedStyle(x); return { tag: x.tagName, t: x.textContent.trim().replace(/\s+/g, ' ').slice(0, 34), tr: s.transitionProperty, d: s.transitionDuration, id: x.dataset.id } });
    if (inf.tag === 'DIV' && (inf.tr === 'all' || inf.tr === 'none')) continue;
    await e.scrollIntoViewIfNeeded().catch(() => {}); await p.mouse.move(2, 450); await p.waitForTimeout(40);
    const kid = await e.evaluateHandle(x => x.firstElementChild || x);
    const a = await st(e) + await st(kid.asElement()); await e.hover({ timeout: 1500, position: inf.tag === 'DIV' ? { x: 12, y: 12 } : undefined }).catch(() => {}); await p.waitForTimeout(330); const z = await st(e) + await st(kid.asElement());
    if (a !== z) hov++; else nob.push(inf.tag + ':' + inf.t);
  }
  console.log('hover changes on', hov, 'elements; none on', nob.length, nob);
  await b.close(); return }
  const cb = await p.$('#audit-sms'); const cs = () => cb.evaluate(c => { const s = getComputedStyle(c); return [s.appearance, s.border, s.borderRadius, s.backgroundColor, s.backgroundImage.slice(0, 40), s.width, s.accentColor].join(' ; ') });
  console.log('checkbox', await cs()); await cb.click(); console.log('  ticked', await cb.isChecked(), await cs()); await (await cb.$('xpath=..')).screenshot({ path: process.argv[4] || 'cb.png' }); await cb.click();
  const f = await p.$$(R + 'summary'); const op = () => p.$$eval(R + 'details', d => d.map(x => +x.open).join('')); console.log('FAQ start', await op());
  for (const i of [2, 5, 5]) { await f[i].click(); await p.waitForTimeout(500); console.log('  click', i, await op()) }
  const links = await p.$$eval(R + 'a', a => a.map(x => x.getAttribute('href') + ' [' + (x.target || '-') + ']')); const c = {}; links.forEach(l => c[l] = (c[l] || 0) + 1); console.log('links', c);
  for (const h of new Set(links.map(l => l.split(' ')[0]).filter(h => h[0] === '#'))) { await p.evaluate(() => scrollTo(0, 0)); await p.waitForTimeout(100); await (await p.$(R + `a[href="${h}"]`)).click(); await p.waitForTimeout(3200); console.log('  anchor', h, 'lands at', await p.evaluate(h => Math.round(document.querySelector(h)?.getBoundingClientRect().top ?? -9999), h)) }
  console.log('errors', errs, 'scrollWidth', await p.evaluate(() => document.documentElement.scrollWidth), 'alts missing', await p.$$eval(R + 'img', i => i.filter(x => !x.alt).length), 'h1', await p.$$eval('h1', h => h.length));
  await b.close();
})();
