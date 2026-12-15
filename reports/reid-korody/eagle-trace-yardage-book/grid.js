const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 336*6+50, height: 672*3+30 } });
  await p.goto('file://' + process.argv[2]);
  await p.addStyleTag({ content: 'body{display:flex;flex-wrap:wrap;gap:6px;width:2050px}.cover{display:none}' });
  await p.waitForTimeout(1500); await p.screenshot({ path: 'grid.png', fullPage: true }); await b.close();
})();
