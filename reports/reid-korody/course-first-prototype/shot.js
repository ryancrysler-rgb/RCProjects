const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 336, height: 672 } });
  await p.goto('file://' + process.argv[2]); await p.waitForTimeout(1500);
  await p.pdf({ path: process.argv[3], width: '3.5in', height: '7in', printBackground: true });
  const pgs = await p.$$('.pg');
  for (const i of (process.argv[4]||'').split(',').filter(Boolean)) await pgs[+i].screenshot({ path: 'p' + i + '.png' });
  // fit check: anything overflowing its page
  const bad = await p.evaluate(() => [...document.querySelectorAll('.pg')].map((s, i) => {
    const f = s.querySelector('footer'), info = s.querySelector('.info');
    return info && f && info.getBoundingClientRect().bottom > f.getBoundingClientRect().top + 1 ? i : null }).filter(x => x !== null));
  console.log('overflow pages', JSON.stringify(bad)); await b.close();
})();
