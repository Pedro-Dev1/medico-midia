// uso: NODE_PATH=$(npm root -g) node render-capa.js saida.png "tag" "título" "subtítulo"
const {chromium}=require('playwright');(async()=>{
const [out,tag,titulo,sub]=process.argv.slice(2);
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/capa.html?'+new URLSearchParams({tag,titulo,sub}));await p.waitForTimeout(400);
await p.screenshot({path:out});await b.close();console.log('ok',out)})();
