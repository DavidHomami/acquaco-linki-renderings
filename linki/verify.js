// usage: node verify.js <handle>  -> checks .js data + clicks each variant URL and reads featured image
const {chromium}=require('playwright');const h=process.argv[2];
(async()=>{
const p0=await (await fetch(`https://acquaco.com/products/${h}.js?ts=${Date.now()}`)).json();
const b=await chromium.launch();const pg=await (await b.newContext({viewport:{width:1300,height:900}})).newPage();
let ok=0,res=[];
for(const v of p0.variants){
  await pg.goto(`https://acquaco.com/products/${h}?variant=${v.id}`,{waitUntil:'domcontentloaded',timeout:60000});await pg.waitForTimeout(1500);
  const src=await pg.evaluate(()=>{const i=document.querySelector('#product-featured-image');return i&&(i.getAttribute('src')||i.dataset.src||'')});
  const want=v.featured_image?v.featured_image.src.split('/').pop().split('?')[0].replace(/\.jpg$/,''):'NONE';
  const good=src&&src.includes(want)&&want.startsWith(v.sku);
  if(good)ok++;res.push(`${good?'OK ':'BAD'} ${v.sku} -> ${(src||'').split('/').pop().split('?')[0]}`);
  if(v.sku.endsWith('PGL'))await pg.screenshot({path:`${h}_PGL.png`});
}
console.log(res.join('\n'));console.log(`${ok}/${p0.variants.length} correct, images ${p0.images.length}`);await b.close();})();
