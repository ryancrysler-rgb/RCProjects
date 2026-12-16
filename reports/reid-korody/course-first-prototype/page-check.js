const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1100, height: 1400 }, deviceScaleFactor: 2 });
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('file://' + process.argv[2]); await p.waitForTimeout(800);
  const keys = await p.evaluate(() => DATA.catalog.filter(c => c.status === 'ready').map(c => c.key));
  const bad = [];
  for (const k of keys) {
    const r = await p.evaluate((k) => { document.querySelector('#q').value=''; document.querySelector('#q').dispatchEvent(new Event('input'));
      const btn=[...document.querySelectorAll('#res button')].find(b=>b.dataset.k===k); btn.click();
      const rows=[...document.querySelectorAll('#t tbody tr')]; const txt=document.querySelector('#t').innerText;
      return { rows: rows.length, dz: /leaves \d+ \(dead zone\)/.test(txt) }; }, k);
    if (r.rows !== 18 || r.dz) bad.push(k + ' ' + JSON.stringify(r));
  }
  console.log('page: ' + keys.length + ' ready courses rendered', bad.length ? 'BAD ' + bad.join('; ') : '18 rows each, no dead-zone prescription', errs.length ? 'ERRORS ' + errs.join(' | ') : 'no script errors');
  await p.evaluate(() => { const btn=[...document.querySelectorAll('#res button')].find(b=>b.dataset.k==='forest-oaks'); btn.click(); });
  await p.fill('#driver', '300'); await p.selectOption('#lbclub', 'Hybrid'); await p.fill('#lb', '235'); await p.waitForTimeout(400);
  await p.locator('main').screenshot({ path: process.argv[3] });
  await b.close();
})();
