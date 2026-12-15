const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 336, height: 672 }, deviceScaleFactor: 2 });
  await p.goto('file://' + process.argv[2]); await p.waitForTimeout(1500);
  const r = await p.evaluate(() => { const f = document.querySelector('footer').getBoundingClientRect().top, b = document.querySelector('.box').getBoundingClientRect().bottom;
    return { gap: f - b, wide: document.querySelector('table').scrollWidth }; });
  console.log(JSON.stringify(r)); await p.screenshot({ path: 'pocket.png' });
  await p.pdf({ path: process.argv[3], width: '3.5in', height: '7in', printBackground: true }); await b.close(); })();
