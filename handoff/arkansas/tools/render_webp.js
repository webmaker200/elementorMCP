// Capture #c from an HTML file with a transparent background and save it as WebP under 100 KB (encoded in Chromium; no Pillow needed).
// usage: node render_webp.js in.html out.webp [scale]
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const [inp, out, scale] = [process.argv[2], process.argv[3], +(process.argv[4] || 1)];
  const b = await chromium.launch();
  const pg = await b.newPage({ deviceScaleFactor: scale });
  await pg.goto('file://' + require('path').resolve(inp), { waitUntil: 'networkidle' });
  await pg.evaluate(() => document.fonts.ready);
  const png = await pg.locator('#c').screenshot({ omitBackground: true });
  const enc = await b.newPage();
  let q = 0.92, data;
  for (; q >= 0.4; q -= 0.06) {
    data = await enc.evaluate(async ([src, q]) => {
      const img = new Image(); img.src = src; await img.decode();
      const c = document.createElement('canvas'); c.width = img.width; c.height = img.height;
      c.getContext('2d').drawImage(img, 0, 0);
      return c.toDataURL('image/webp', q);
    }, ['data:image/png;base64,' + png.toString('base64'), q]);
    if (Buffer.from(data.split(',')[1], 'base64').length < 100000) break;
  }
  const buf = Buffer.from(data.split(',')[1], 'base64');
  fs.writeFileSync(out, buf);
  console.log(out, buf.length, 'bytes, quality', q.toFixed(2));
  await b.close();
})();
