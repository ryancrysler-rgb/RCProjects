const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:816,height:1056}});const errs=[];p.on('pageerror',e=>errs.push(String(e)));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
await p.goto('file://'+process.argv[2],{waitUntil:'networkidle'});await p.waitForTimeout(1500);
await p.screenshot({path:process.argv[3],fullPage:true});
const n=await p.evaluate(()=>document.body.scrollHeight);console.log('height',n,'errors',errs.slice(0,5));
await p.pdf({path:process.argv[4],width:'8.5in',height:'11in',printBackground:true});await b.close()})();
