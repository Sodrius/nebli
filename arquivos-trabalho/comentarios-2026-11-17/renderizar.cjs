const fs=require('fs');
const path=require('path');
const {chromium}=require('/Users/davisousa/homebrew/lib/node_modules/rea-agents/node_modules/playwright-core');
const root=__dirname;
(async()=>{
 const browser=await chromium.launch({headless:true,executablePath:'/Users/davisousa/Library/Caches/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-mac-arm64/chrome-headless-shell'});
 const manifest=JSON.parse(fs.readFileSync(path.join(root,'render-manifest.json'),'utf8'));
 const out=[];
 for(const width of [390,1280]){
  const page=await browser.newPage({viewport:{width,height:width===390?844:900}});
  for(const [i,m] of manifest.entries()){
   await page.goto('file://'+m.file);
   await page.evaluate(()=>Promise.all([...document.images].map(im=>im.decode().catch(()=>{}))));
   if(width===390)await page.evaluate(()=>document.documentElement.classList.add('mobile'));
   const metrics=await page.evaluate(()=>({
    overflow:document.documentElement.scrollWidth>innerWidth+1,
    height:document.documentElement.scrollHeight,
    images:[...document.images].map(x=>({loaded:x.complete&&x.naturalWidth>0,width:x.getBoundingClientRect().width,height:x.getBoundingClientRect().height,natural_width:x.naturalWidth,src:x.src.split('/').at(-1)})),
    comment:(()=>{const x=document.querySelector('#kh-extra');return x?{font:parseFloat(getComputedStyle(x).fontSize),bottom:x.getBoundingClientRect().bottom,scroll:x.scrollHeight,client:x.clientHeight}:null})()
   }));
   out.push({...m,width,...metrics});
   if(m.side==='Back'&&width===390)await page.screenshot({path:path.join(root,'render',m.nid+'-390.png'),fullPage:true});
   if(i%60===0)console.log(width,i,'/',manifest.length);
  }
  await page.close();
 }
 fs.writeFileSync(path.join(root,'render-metricas.json'),JSON.stringify(out,null,1));
 await browser.close();console.log('concluído',out.length);
})().catch(e=>{console.error(e);process.exit(1)});
