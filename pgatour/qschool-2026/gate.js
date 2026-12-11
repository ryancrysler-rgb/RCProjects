const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage();
  await p.goto('file:///home/user/rc-greenlight/tools/Handcraft%20Gate.html'); await p.waitForTimeout(1500);
  for (const f of process.argv.slice(2)) {
    const r = await p.evaluate((f) => runOneAsync('file://' + f), f);
    if (r.notFound) { console.log(f, 'NOT FOUND'); continue; }
    const pick = (a) => a.map((x) => typeof x === 'string' ? x : JSON.stringify(x).slice(0, 330));
    console.log('\n==', f.split('/').pop(), '| geo', r.geo.bad.length, 'ink', r.geo.ink.length, '| consist', r.consist.length, '| math', r.math.length, '| claims', r.claims.sentenceCount, 'sentences', r.claims.findings.length, 'findings');
    for (const x of pick(r.geo.bad.concat(r.geo.ink)).slice(0, 8)) console.log('  GEO', x);
    for (const x of pick(r.consist)) console.log('  CON', x);
    for (const x of pick(r.math)) console.log('  MATH', x);
    for (const x of pick(r.claims.findings).slice(0, 40)) console.log('  CLM', x);
  }
  await b.close();
})();
