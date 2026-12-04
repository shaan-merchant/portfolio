// Render an SVG to an 800x500 PNG for a quick visual check.
// Usage: node tools/thumbnails/render.cjs /abs/path/in.svg /abs/path/out.png  (needs playwright)
const { chromium } = require('playwright');
(async () => {
  const [file, out] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 800, height: 500 } });
  await p.goto('file://' + file); await p.screenshot({ path: out }); await b.close();
})();
