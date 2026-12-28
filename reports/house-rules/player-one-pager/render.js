const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 816, height: 1056 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'one-pager.html')); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
  const fit = await p.evaluate(() => { const s = document.querySelector('.sheet'); const bad = [];
    document.querySelectorAll('.sheet *').forEach((e) => { if (e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).overflow !== 'visible') bad.push(e.className); });
    const m = document.querySelector('main'); return { main: [m.scrollHeight, m.clientHeight], sheet: [s.scrollHeight, s.clientHeight], fonts: [...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family).filter((v,i,a)=>a.indexOf(v)===i), bad }; });
  console.log(JSON.stringify(fit));
  await p.screenshot({ path: path.join(__dirname, 'one-pager.png'), fullPage: false });
  await p.pdf({ path: path.join(__dirname, 'one-pager.pdf'), width: '8.5in', height: '11in', printBackground: true, pageRanges: '1' });
  await b.close();
})();
