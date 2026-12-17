// uso: node render.js <pasta-templates> <arquivo.html> <n-slides|0> <saida-dir> [nome]
const {chromium}=require('playwright');(async()=>{const [d,f,n,o,nm]=process.argv.slice(2);const b=await chromium.launch();
const N=+n||1;for(let i=1;i<=N;i++){const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+d+'/'+f+'#'+i);await p.waitForTimeout(400);await p.screenshot({path:o+'/'+(+n?'slide-'+i:nm)+'.png'});}await b.close()})();
