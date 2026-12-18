const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:560,height:794},deviceScaleFactor:3});
await p.goto('file://'+process.cwd()+'/page.html');await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:'bon-cadeau-gael-faye.png'});
await p.pdf({path:'bon-cadeau-gael-faye.pdf',width:'148mm',height:'210mm',printBackground:true});await b.close()})()
