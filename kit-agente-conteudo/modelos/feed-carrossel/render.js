const {chromium}=require('playwright');(async()=>{const d=process.argv[2],o=process.argv[3];const b=await chromium.launch();for(let i=1;i<=8;i++){const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+d+'/carrossel.html#'+i);await p.waitForTimeout(400);await p.screenshot({path:o+'/slide-'+i+'.png'});}await b.close()})();
