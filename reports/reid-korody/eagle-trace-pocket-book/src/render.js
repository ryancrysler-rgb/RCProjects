const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:336,height:672}});
await p.goto('file://'+__dirname+'/book/eagle-trace-pocket-book.html');await p.waitForTimeout(2500);
const r=await p.evaluate(()=>[...document.querySelectorAll('.pg')].map((pg,i)=>{const f=pg.querySelector('footer');const ft=f?f.getBoundingClientRect().top:pg.getBoundingClientRect().bottom;let worst=0,who='';
pg.querySelectorAll('*').forEach(e=>{if(e.closest('footer'))return;const r=e.getBoundingClientRect();if(!r.height)return;const o=r.bottom-ft;if(o>worst){worst=o;who=e.className||e.tagName}; const ow=r.right-pg.getBoundingClientRect().right; if(ow>1&&ow>worst){worst=ow;who='W:'+(e.className||e.tagName)}});
const sc=[...pg.querySelectorAll('*')].filter(e=>e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).overflow!=='visible').length;
return {i,worst:Math.round(worst),who,sc}}));
console.log(JSON.stringify(r.filter(x=>x.worst>0||x.sc)));console.log('pages',r.length);
await p.pdf({path:__dirname+'/book/eagle-trace-pocket-book.pdf',width:'3.5in',height:'7in',printBackground:true});
for(const i of [0,4,12,14,19,20]){const el=(await p.$$('.pg'))[i];if(el)await el.screenshot({path:__dirname+'/shot'+i+'.png'});}
await b.close();})();
