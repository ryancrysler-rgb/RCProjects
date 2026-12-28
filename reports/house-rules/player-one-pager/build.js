// 2027 House Rules · player edition one-pager (owner 2026-12-28: "Can I get a player edition one pager for the house rules").
// Every rule's name and words come from rc-greenlight automation/house-rules.js (plain.says), word for word.
// node build.js [path to rc-greenlight]  →  one-pager.html ; node render.js → one-pager.pdf + .png
const fs = require('fs'), path = require('path');
const REPO = process.argv[2] || '/home/user/rc-greenlight';
const HR = require(path.join(REPO, 'automation/house-rules.js'));
const lockSrc = fs.readFileSync(path.join(REPO, 'brand/lockup.html'), 'utf8');
const lockCss = lockSrc.match(/\.lock\{[\s\S]*?\.lock \.desc \.s\{[^}]*\}/)[0];
const lockHtml = lockSrc.match(/copy from here[^\n]*\n([\s\S]*?)<!-- ─── to here/)[1].replace('--lk:1.8', '--lk:1.05');
const qr = fs.readFileSync(path.join(__dirname, 'qr.svg'), 'utf8').replace(/<\?xml[^>]*>/, '');
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/(\d+[–-]\d+(?: (?:yards|feet))?)/g, '<span style="white-space:nowrap">$1</span>');
const nn = HR.NON_NEGOTIABLES.map((n, i) => `<div class="nn"><div class="no">${i + 1}</div><div><h3>${esc(n.name)}</h3><p>${esc(n.plain.says)}</p></div></div>`).join('');
const ranked = HR.rankedHouseRules().map((r) => `<div class="hr"><div class="pos">${r.rank}</div><div><h4>${esc(r.name)}${(HR.HOUSE_RULES_RANKED.find((x) => x.rank === r.rank) || {}).reading ? ' <span class="rd">a reading</span>' : ''}</h4><p>${esc(r.says)}</p></div></div>`).join('');
const html = `<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>${esc(HR.EDITION)} · Player edition</title>
<link href="https://fonts.googleapis.com/css2?family=Archivo:ital,wdth,wght@0,62..125,400..900;1,62..125,400..900&family=Hanken+Grotesk:wght@400;500;600;700&family=JetBrains+Mono:wght@400;600;700&display=swap" rel="stylesheet">
<style>
:root{--g950:#0E2018;--g900:#163024;--g800:#1B5238;--g700:#1E7048;--g400:#5BD891;--g300:#97E9BB;--g200:#C5F2D7;--g100:#E3F8EC;--lime:#B4EA32;--lime4:#CDF36A;--paper:#FBF9F3;--paper1:#F4F0E6;--paper2:#E9E2D1;--ink9:#101914;--ink7:#33433B;--ink5:#5F6E64;--fd:"Archivo",sans-serif;--fs:"Hanken Grotesk",sans-serif;--fm:"JetBrains Mono",ui-monospace,monospace}
@page{size:8.5in 11in;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:var(--paper);color:var(--ink9);font-family:var(--fs);-webkit-font-smoothing:antialiased}
${lockCss}
.sheet{width:816px;height:1056px;overflow:hidden;display:flex;flex-direction:column;position:relative}
.flag{height:10px;background:repeating-conic-gradient(var(--g950) 0 25%,#fff 0 50%) 0 0/10px 10px}
header{background:var(--g950);color:#fff;padding:18px 34px 16px;display:flex;align-items:center;justify-content:space-between;gap:20px}
.ttl{text-align:right}
.ttl .k{font-family:var(--fm);font-size:9.5px;letter-spacing:.18em;text-transform:uppercase;color:var(--lime)}
.ttl h1{font-family:var(--fd);font-style:italic;font-weight:900;font-stretch:110%;font-size:31px;letter-spacing:-.02em;line-height:1;margin-top:4px}
.lights{display:flex;gap:6px;justify-content:flex-end;margin-top:8px}
.lights i{width:11px;height:11px;border-radius:50%;background:var(--lime);box-shadow:0 0 8px rgba(180,234,50,.7)}
.kerb{height:6px;background:repeating-linear-gradient(90deg,var(--lime) 0 22px,#fff 22px 44px)}
main{flex:1;padding:14px 34px 0;display:flex;flex-direction:column;gap:10px}
.purpose{font-family:var(--fd);font-style:italic;font-weight:800;font-size:15.5px;line-height:1.25;color:var(--g800);border-left:5px solid var(--lime);padding:2px 0 2px 12px}
.purpose span{display:block;font-family:var(--fs);font-style:normal;font-weight:500;font-size:11px;color:var(--ink7);margin-top:3px}
.sector{align-self:flex-start;display:inline-block;padding:4px 16px 5px;background:var(--g950);color:var(--lime);font-family:var(--fm);font-size:9.5px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;clip-path:polygon(7px 0,100% 0,calc(100% - 7px) 100%,0 100%)}
.nns{display:grid;grid-template-columns:repeat(5,1fr);gap:8px}
.nn{background:var(--g950);color:#fff;padding:10px 10px 11px;display:flex;flex-direction:column;gap:6px;box-shadow:inset 0 3px 0 var(--lime)}
.nn .no{font-family:var(--fd);font-style:italic;font-weight:900;font-stretch:120%;font-size:24px;line-height:1;color:var(--lime)}
.nn h3{font-family:var(--fd);font-style:italic;font-weight:900;font-size:12.5px;line-height:1.12;letter-spacing:-.01em;margin-bottom:5px}
.nn p{font-size:9.6px;line-height:1.36;color:var(--g200)}
.check{display:grid;grid-template-columns:auto 1fr;gap:12px;align-items:center;background:var(--g100);border:1px dashed var(--g700);padding:8px 12px}
.check b{font-family:var(--fd);font-style:italic;font-weight:900;font-size:14px;color:var(--g800);white-space:nowrap}
.check p{font-size:10.4px;line-height:1.35;color:var(--ink9)}
.hrs{display:grid;grid-template-columns:1fr 1fr;gap:7px 16px;grid-auto-flow:row}
.hr{display:grid;grid-template-columns:30px 1fr;gap:8px;border-left:4px solid var(--lime);background:var(--paper1);padding:6px 9px 7px 6px}
.hr .pos{font-family:var(--fd);font-style:italic;font-weight:900;font-stretch:120%;font-size:19px;line-height:1;color:var(--g700);text-align:right}
.hr h4{font-family:var(--fd);font-style:italic;font-weight:900;font-size:11.8px;line-height:1.15;color:var(--g950);margin-bottom:2px}
.hr p{font-size:9.5px;line-height:1.34;color:var(--ink7)}
.rd{font-family:var(--fm);font-style:normal;font-weight:600;font-size:7.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--g800);border:1px solid var(--g700);padding:0 4px;vertical-align:2px}
.order{display:flex;align-items:center;justify-content:space-between;gap:18px;font-size:10.2px;line-height:1.35;color:var(--ink7);border-top:1px dashed var(--ink5);padding-top:7px}
.order b{color:var(--g950)}
.qr{display:flex;align-items:center;gap:9px;flex:0 0 auto}
.qr .code{width:66px;height:66px;padding:4px;background:#fff;border:2px solid var(--g950)}
.qr .code svg{width:100%;height:100%;display:block}
.qr .ql{font-family:var(--fm);font-size:8px;letter-spacing:.12em;text-transform:uppercase;line-height:1.45;color:var(--ink7)}
.qr .ql b{color:var(--g800)}
footer{background:var(--g950);color:var(--g200);padding:9px 34px;display:flex;justify-content:space-between;align-items:center;font-family:var(--fm);font-size:8.5px;letter-spacing:.12em;text-transform:uppercase;margin-top:12px}
footer b{color:var(--lime);font-weight:700}
</style></head><body><div class="sheet">
<div class="flag"></div>
<header>${lockHtml}<div class="ttl"><div class="k">Player edition</div><h1>${esc(HR.EDITION)}</h1><div class="lights"><i></i><i></i><i></i><i></i><i></i></div></div></header>
<div class="kerb"></div>
<main>
<div class="purpose">${esc(HR.PURPOSE.says)}<span>${esc(HR.PURPOSE.tour)}</span></div>
<div class="sector">The five non-negotiables · in order</div>
<div class="nns">${nn}</div>
<div class="check"><b>The Check</b><p>${esc(HR.THE_CHECK.plain.says)}</p></div>
<div class="sector">The house rules · by rank</div>
<div class="hrs">${ranked}</div>
<div class="order"><div><b>The order of work.</b> ${esc(HR.ORDER_OF_WORK.says)}</div><div class="qr"><div class="code">${qr}</div><div class="ql">Scan for<br>every rule<br><b>in full</b></div></div></div>
</main>
<footer><span>rcgreenlight.com/house-rules</span><span>Player edition · <b>${esc(HR.EDITION)}</b></span></footer>
<div class="flag"></div>
</div></body></html>`;
fs.writeFileSync(path.join(__dirname, 'one-pager.html'), html);
console.log('wrote one-pager.html ·', HR.VERSION, '·', HR.NON_NEGOTIABLES.length, 'non-negotiables ·', HR.rankedHouseRules().length, 'house rules');
