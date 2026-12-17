const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const out=process.argv[2];const list=process.argv.slice(3);
for(const [w,h,tag] of [[1280,800,'d'],[390,844,'m']]){
 const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:1});
 for(const u of list){for(const pins of [0,1]){
  await p.goto('file://'+require('path').resolve(__dirname,'..','examples',u)+(pins?'?pins':''));await p.waitForTimeout(400);
  const n=u.replace('/','-').replace('.html','');
  await p.screenshot({path:`${out}/${n}-${tag}${pins?'-pins':''}.png`,fullPage:true});}}
 await p.close();}
await b.close();})();
