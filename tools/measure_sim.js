const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:900,height:500}});
p.on('pageerror',e=>console.log('PAGEERR',e.message.slice(0,200)));
await p.goto('file://'+process.argv[2],{waitUntil:'load',timeout:180000});await p.waitForTimeout(5000);
await p.click('#speedBtns button[data-sp="4"]').catch(e=>console.log('nospd'));
for(let i=0;i<8;i++){await p.waitForTimeout(15000);console.log(JSON.stringify(await p.evaluate(()=>{const S=window.__S;return S?{ok:S.ok,t:+S.t.toFixed(1),fed:S.fed,done:S.done,cyc:S.cyc.slice(-6),log:S.log.slice(-3)}:'noS'})))}
await p.screenshot({path:'pw/s2.png'});await b.close()})();
