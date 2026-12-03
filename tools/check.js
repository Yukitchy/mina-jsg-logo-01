// 実ブラウザで10案＋ボードを撮って崩れを確かめ、OGP画像を作る。使い方: (python3 -m http.server 8811 &) ; node tools/check.js
const {chromium}=require(process.env.HOME+'/.dev-browser/node_modules/playwright-core');
const U=process.env.U||'http://localhost:8811/';
const go=async(p,u)=>{for(let i=0;i<3;i++){try{await p.goto(u,{timeout:45000});await p.evaluate(()=>document.fonts.ready);if(await p.$('.lk'))return}catch(e){}}throw new Error('load fail '+u)};
(async()=>{const b=await chromium.launch({channel:'chrome'});let bad=0;const ok=(c,m)=>{console.log((c?'✅':'❌')+' '+m);if(!c)bad++};
const pages=[...Array(10)].map((_,i)=>String(i+1)).concat(['']);
for(const n of pages){const tag=n||'board';
 for(const [w,h,d] of [[1440,900,'pc'],[390,844,'sp']]){
  const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:2});const errs=[];p.on('pageerror',e=>errs.push(e.message));
  await go(p,U+n+(n?'/':''));await p.waitForTimeout(400);
  const g=await p.evaluate(()=>({ov:document.documentElement.scrollWidth>innerWidth+1,
    fonts:[...document.fonts].filter(f=>f.status==='loaded').length,
    clip:[...document.querySelectorAll('.big,.sm,.rev,.hm-bar')].filter(e=>{const r=e.getBoundingClientRect();return [...e.querySelectorAll('.lk')].some(l=>l.getBoundingClientRect().right>r.right+1)}).length}));
  ok(!g.ov,`${tag}${d} 横はみ出しなし`);ok(g.fonts>=10,`${tag}${d} 書体読込 ${g.fonts}`);ok(!g.clip,`${tag}${d} ロゴが枠からはみ出さない(${g.clip})`);ok(!errs.length,`${tag}${d} JSエラーなし`);
  if(n){await p.screenshot({path:`shots/${n}-${d}.png`,fullPage:d==='pc'});
   if(d==='pc'){for(const [sel,f] of [['.hm','header'],['.sm','20px']]){const bb=await p.locator(sel).first().boundingBox();await p.screenshot({path:`shots/${n}-${f}.png`,clip:bb,fullPage:true})}}}
  else await p.screenshot({path:`shots/board-${d}.png`});
  await p.close()}
 const p=await b.newPage({viewport:{width:1200,height:630}});await go(p,U+n+(n?'/':''));await p.evaluate(()=>{document.body.classList.add('og');return document.fonts.ready});await p.waitForTimeout(300);
 await p.screenshot({path:`shots/${n?'og-'+n:'og'}.jpg`,type:'jpeg',quality:88});await p.close()}
await b.close();process.exit(bad?1:0)})();
