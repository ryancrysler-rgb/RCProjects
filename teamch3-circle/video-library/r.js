const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});
for(const [v,h] of require('./new.json')){await p.setContent(h);await p.evaluate(()=>document.fonts.ready);
const o=await p.evaluate(()=>{const c=document.querySelector('h1').getBoundingClientRect(),f=document.querySelector('.f').getBoundingClientRect();return f.top-c.bottom});if(o<5)console.log('TIGHT',v,o);
await p.screenshot({path:`up/${v}.jpg`,type:'jpeg',quality:88})}await b.close()})()
