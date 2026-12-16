// Render ../assets/mh-icon-*.svg to 96x96 transparent PNGs (converted to WebP by prepare step). usage: node rasterize_icons.js
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => { const A = path.join(__dirname, '..', 'assets'); const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 96, height: 96 } });
  for (const f of fs.readdirSync(A).filter(f => /^mh-icon-.*\.svg$/.test(f))) {
    const svg = fs.readFileSync(path.join(A, f), 'utf8').replace('width="24" height="24"', 'width="96" height="96"');
    await pg.setContent(`<html><body style="margin:0;background:transparent">${svg}</body></html>`);
    await pg.screenshot({ path: path.join(A, f.replace('.svg', '.png')), omitBackground: true, clip: { x: 0, y: 0, width: 96, height: 96 } }); }
  await b.close(); })();
