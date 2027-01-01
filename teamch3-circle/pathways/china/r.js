const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();
const go=async(f,w,h,s,png,pdf)=>{const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:s});p.on('requestfailed',r=>console.log('FAILED',r.url()));await p.goto('file://'+__dirname+'/'+f);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
console.log(f,await p.evaluate(()=>[document.documentElement.scrollWidth,document.documentElement.scrollHeight,JSON.stringify([...document.querySelectorAll('div')].filter(d=>d.scrollHeight>d.clientHeight+1&&d.clientHeight>200).map(d=>[d.scrollHeight,d.clientHeight]))]));
await p.screenshot({path:__dirname+'/'+png});if(pdf)await p.pdf({path:__dirname+'/'+pdf,format:'Letter',printBackground:true});await p.close()};
await go('China.html',816,1056,2,'china.png','china.pdf');await go('ChinaInstagram.html',1080,1350,1,'china-ig.png');await go('Schedule.html',1080,1350,1,'schedule-ig.png');await b.close()})()
