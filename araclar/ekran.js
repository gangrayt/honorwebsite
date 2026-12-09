const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const errs=[];
for(const [w,h,n] of [[1380,900,'D'],[390,844,'M']]){const p=await b.newPage({viewport:{width:w,height:h}});p.on('pageerror',e=>errs.push(e.message));
for(const v of ['kahramanlar','esyalar','hakkinda']){await p.goto('http://127.0.0.1:8765/#'+v);await p.waitForTimeout(900);await p.screenshot({path:`${n}-${v}.png`});errs.push(v+':'+await p.evaluate(()=>document.documentElement.scrollWidth))}
await p.goto('http://127.0.0.1:8765/#esyalar');await p.waitForTimeout(600);await p.evaluate(()=>scrollTo(0,700));await p.waitForTimeout(300);await p.screenshot({path:`${n}-esya2.png`});
await p.goto('http://127.0.0.1:8765/#kahramanlar');await p.waitForTimeout(600);await p.click('.kart');await p.waitForTimeout(400);await p.screenshot({path:`${n}-dty.png`});
await p.close()}
console.log(errs);await b.close()})();
