// node extract.js <design.html> <out.json>   reads the design in a browser and writes its <main> as a tree of elements with the
// winning CSS declarations per width bucket (all / <=1000 / <=680 / <=480) for the element, :hover, ::before and ::after.
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1440, height: 900 } });
  await p.goto('file://' + process.argv[2]); await p.waitForSelector('main'); await p.waitForTimeout(2500);
  const out = await p.evaluate(() => {
    const PHY = {}; for (const p of ['padding', 'margin']) for (const [a, b] of [['block-start', 'top'], ['block-end', 'bottom'], ['inline-start', 'left'], ['inline-end', 'right']]) PHY[`${p}-${a}`] = `${p}-${b}`;
    const BK = [1440, 1000, 680, 480], rules = [], notes = [];
    const spec = s => { const t = s.replace(/:not\(([^)]*)\)/g, ' $1').replace(/::?(before|after)/g, ' el '); return (t.match(/#[\w-]+/g) || []).length * 10000 + (t.match(/\.[\w-]+|\[[^\]]+\]|:(?!:)[\w-]+/g) || []).length * 100 + (t.match(/(^|[\s>+~,(])[a-z][\w-]*/g) || []).length; };
    const split = s => { const o = []; let d = 0, c = ''; for (const ch of s) { if (ch === '(') d++; if (ch === ')') d--; if (ch === ',' && !d) { o.push(c.trim()); c = '' } else c += ch } o.push(c.trim()); return o; };
    let ord = 0;
    const add = (rs, max, min) => { for (const r of rs) {
      if (r.cssRules && r.media) { const m = r.media.mediaText, x = /max-width: ?(\d+)px/.exec(m), n = /min-width: ?(\d+)px/.exec(m); if (/prefers|print/.test(m)) continue; add(r.cssRules, x ? +x[1] : max, n ? +n[1] : min); continue; }
      if (!r.selectorText) continue;
      const d = {}; for (let i = 0; i < r.style.length; i++) { const k = r.style[i]; d[PHY[k] || k] = [r.style.getPropertyValue(k), r.style.getPropertyPriority(k) ? 1 : 0]; }
      // shorthands that hold var() come back empty: keep the raw one
      for (const k in d) if (d[k][0] === '') { delete d[k]; }
      for (const sel of split(r.selectorText)) {
        let base = sel, st = 'self'; const m = /::?(before|after)$/.exec(base); if (m) { st = m[1]; base = base.slice(0, -m[0].length) || '*'; }
        if (/:hover$/.test(base)) { st = st === 'self' ? 'hover' : 'hover' + st; base = base.replace(/:hover$/, '') } else if (/:hover|:focus|::|:-/.test(base)) { if (!/focus|webkit|placeholder|skip|\.ft|\.nav/.test(base)) notes.push(sel); continue; }
        rules.push({ base, st, d, max: max || 9999, min: min || 0, s: spec(sel), o: ord++ });
      }
    } };
    for (const ss of document.styleSheets) { try { add(ss.cssRules) } catch (e) { } }
    const dummy = document.createElement('i').style;
    const css = d => { dummy.cssText = ''; for (const k in d) dummy.setProperty(k, d[k]); return dummy.cssText; };
    function styles(el) {
      const mine = rules.filter(r => { try { return el.matches(r.base) } catch (e) { return false } }), res = {};
      const inl = {}; for (let i = 0; i < el.style.length; i++) { const k = el.style[i]; inl[PHY[k] || k] = [el.style.getPropertyValue(k), el.style.getPropertyPriority(k) ? 1 : 0]; }
      for (const st of ['self', 'hover', 'before', 'after']) {
        let prev = {}; res[st] = [];
        BK.forEach((w, i) => {
          const win = {}; for (const r of mine) if (r.st === st && r.max >= w && r.min <= w) for (const k in r.d) { const [v, im] = r.d[k], key = [im, r.s, r.o], c = win[k]; if (!c || key[0] - c.key[0] || key[1] - c.key[1] || key[2] - c.key[2]) if (!c || (key[0] - c.key[0] || key[1] - c.key[1] || key[2] - c.key[2]) > 0) win[k] = { v, key }; }
          if (st === 'self') for (const k in inl) { const [v, im] = inl[k], c = win[k]; if (!c || im >= c.key[0]) win[k] = { v, key: [im, 1e6, 0] }; }
          const now = {}; for (const k in win) now[k] = win[k].v;
          const diff = {}; for (const k in now) if (now[k] !== prev[k]) diff[k] = now[k]; for (const k in prev) if (!(k in now)) diff[k] = 'initial';
          res[st].push(diff); prev = now;
        });
      }
      return res;
    }
    const INH = ['font-family', 'font-size', 'font-weight', 'font-style', 'line-height', 'letter-spacing', 'color', 'text-align', 'white-space'];
    const comp = el => { const c = getComputedStyle(el), o = {}; for (const k of [...INH, 'width', 'height', 'stroke', 'fill', 'stroke-width', 'stroke-linecap', 'stroke-linejoin', 'display']) o[k] = c.getPropertyValue(k); const r = el.getBoundingClientRect(); o.box = [r.x, r.y + scrollY, r.width, r.height].map(v => Math.round(v * 10) / 10); return o; };
    const svg = el => {
      const c = getComputedStyle(el), u = el.querySelector('use'), s = u && document.querySelector(u.getAttribute('href')); let inner, vb;
      if (s) { inner = s.innerHTML; vb = s.getAttribute('viewBox') } else { inner = el.innerHTML; vb = el.getAttribute('viewBox') }
      return { use: u && u.getAttribute('href').slice(3), vb, inner, fill: c.fill, stroke: c.stroke, sw: c.strokeWidth, cap: c.strokeLinecap, join: c.strokeLinejoin, color: c.color, img: s && s.innerHTML.length > 4000 };
    };
    const IDX = new Map([...document.querySelectorAll('main *')].map((e, i) => [e, i]));
    const INL = new Set(['A', 'B', 'SPAN', 'SMALL', 'BR', 'STRONG', 'EM', 'SUP']);
    const leaf = el => { if (!el.textContent.trim()) return false; return [...el.querySelectorAll('*')].every(x => INL.has(x.tagName) && x.textContent.trim() || x.tagName === 'BR') && [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()) };
    function node(el) {
      const n = { tag: el.tagName.toLowerCase(), cls: el.getAttribute('class') || '', id: el.id || undefined, attrs: {}, st: styles(el), c: comp(el), i: IDX.get(el) };
      for (const a of ['href', 'src', 'alt', 'data-l', 'aria-hidden', 'aria-label', 'scope', 'name', 'type', 'colspan', 'autocomplete', 'required', 'rows', 'placeholder']) if (el.hasAttribute(a)) n.attrs[a] = el.getAttribute(a);
      if (n.tag === 'svg') { n.svg = svg(el); return n; }
      if (['img', 'input', 'textarea', 'select'].includes(n.tag)) { if (n.tag === 'select') n.options = [...el.options].map(o => [o.value, o.text]); return n; }
      if (leaf(el)) { n.html = el.innerHTML; n.inl = [...el.querySelectorAll('*')].filter(x => x.tagName !== 'BR').map(x => ({ tag: x.tagName.toLowerCase(), cls: x.getAttribute('class') || '', st: styles(x), c: comp(x) })); return n; }
      n.kids = []; for (const k of el.childNodes) { if (k.nodeType === 3) { if (k.textContent.trim()) n.kids.push({ text: k.textContent.trim() }) } else if (k.nodeType === 1 && !['SCRIPT', 'STYLE'].includes(k.tagName)) n.kids.push(node(k)); }
      return n;
    }
    const pg = document.querySelector('.pg'), main = document.querySelector('main');
    return { pg: { st: styles(pg), c: comp(pg) }, main: node(main), notes, total: main.querySelectorAll('*').length, mainTop: main.getBoundingClientRect().top + scrollY };
  });
  fs.writeFileSync(process.argv[3], JSON.stringify(out, null, 1)); console.log('elements', out.total, 'notes', out.notes, 'main top', out.mainTop, fs.statSync(process.argv[3]).size);
  await b.close();
})();
