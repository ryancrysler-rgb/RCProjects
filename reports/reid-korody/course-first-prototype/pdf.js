const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({viewport:{width:1056,height:816}}); await p.goto('file://' + process.argv[2]); await p.waitForTimeout(1500);
  await p.pdf({ path: process.argv[3], width: '11in', height: '8.5in', printBackground: true }); await p.screenshot({ path: 'c.png', fullPage: true }); await b.close(); })();
