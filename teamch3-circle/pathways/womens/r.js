// node r.js : renders the three handouts (PDF + PNG) and Instagram slides, prints overflow
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
const go=async(f,w,h,s,png,pdf)=>{const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:s});p.on('requestfailed',r=>console.log('FAILED',r.url()));await p.goto('file://'+__dirname+'/'+f);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
console.log(f,await p.evaluate(()=>[document.documentElement.scrollWidth,document.documentElement.scrollHeight,JSON.stringify([...document.querySelectorAll('div')].filter(d=>d.scrollHeight>d.clientHeight+1&&d.clientHeight>200).map(d=>[d.scrollHeight,d.clientHeight]))]));
await p.screenshot({path:__dirname+'/'+png});if(pdf)await p.pdf({path:__dirname+'/'+pdf,format:'Letter',printBackground:true});await p.close()};
for(const k of ['LPGA','LET','Asia']){await go(k+'.html',816,1056,2,k+'-handout.png',`TeamFLO Women's ${k} Pathway Handout 2027.pdf`);await go(k+'Instagram.html',1080,1350,1,k+'-instagram.png')}
await b.close()})()
