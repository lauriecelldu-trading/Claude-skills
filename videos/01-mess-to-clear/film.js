// "Steal this skill" 1: from mess to clear. The carried object is one tangled note that untangles itself.
const row=(n,t,w=0)=>{const a=[];for(let i=0;i<=60;i++){const u=i/60;a.push([.08+u*w,.16+n*.17])}return a};
/** a sheet whose lines are a knot until cue, then glide into neat rows */
const sheet=(x,y,w,h,cue,d=.9)=>{const e=new El(D('card',`<svg width="${w-6}" height="${h-6}" style="overflow:visible">${[0,1,2,3,4].map(i=>`<path fill="none" stroke="${i===0?'var(--accent)':'var(--ink)'}" stroke-width="${w*.017}" stroke-linecap="round" stroke-linejoin="round"/>`).join('')}</svg>`),x,y,w,h);
  const P=[...e.n.querySelectorAll('path')],len=[.52,.84,.74,.84,.6],t0=cue===undefined?1e9:cue===-1?-9:T(cue);if(t0>0&&t0<1e8)for(let i=0;i<5;i++)snd(t0+i*.1,'soft',.6,x+w/2,{p:i});
  e.tick(t=>P.forEach((p,i)=>{const u=E.io((t-t0-i*.07)/d),R=row(i,0,len[i]);let s='';for(let j=0;j<=60;j++){const a=j/60*6.283*(1.5+i*.23)+i*1.7,wob=.02*Math.sin(t*1.5+i*2+j*.12),kx=.5+(.33+wob)*Math.sin(a*1.31+i)*Math.cos(a*.37+i*.6),ky=.5+(.32+wob)*Math.cos(a*1.07+i*2.1);const X=(kx+(R[j][0]-kx)*u)*(w-6),Y=(ky+(R[j][1]-ky)*u)*(h-6);s+=(j?'L':'M')+X.toFixed(1)+' '+Y.toFixed(1)}p.setAttribute('d',s)}));return e};
const bubble=(t,x,y)=>{const e=card(`<div class="h" style="font-size:44px;padding:22px 30px 26px;white-space:nowrap">${t}</div>`,x,y);e.n.style.borderRadius='30px 30px 30px 8px';return e};
const phone=(x,y,w,h)=>{const e=new El(D('card',`<div style="position:absolute;left:50%;top:22px;width:110px;height:16px;margin-left:-55px;border-radius:9px;background:var(--ink)"></div><div class="m" style="position:absolute;left:0;right:0;top:78px;text-align:center;font-size:30px;color:var(--soft)">voice note</div><svg width="${w-6}" height="260" style="position:absolute;left:0;top:${h/2-130}px">${Array.from({length:13},(_,i)=>`<rect rx="8" width="15" fill="var(--accent)" x="${(w-6)/2-162+i*25.7}"/>`).join('')}</svg><div style="position:absolute;left:50%;bottom:46px;width:96px;height:96px;margin-left:-48px;border-radius:50%;border:6px solid var(--ink);background:var(--accent)"></div>`),x,y,w,h);e.n.style.cssText+=';border-radius:52px;border-width:7px';
  const R=[...e.n.querySelectorAll('rect')];e.tick(t=>R.forEach((r,i)=>{const a=30+190*Math.abs(Math.sin(t*5.1+i*1.3)*Math.sin(t*2.3+i*.7));r.setAttribute('height',a);r.setAttribute('y',130-a/2)}));return e};
const line=(k,v,y,h=152)=>card(`<div style="display:flex;align-items:center;height:100%;padding:0 32px"><div class="m" style="width:270px;font-size:31px;color:var(--accent2)">${k}</div><div class="h" style="font-size:45px;flex:1">${v}</div></div>`,60,y,960,h);
film({theme:'clay',colors:{accent:'#e5852a',accent2:'#c4661a'},chapters:['MESS','BRIEF','ONE PAGE','PLAIN','CHECK','YOURS'],scenes:[
 {from:'hook',chapter:'MESS',build(){
   headline('Your best ideas',60,345,112);
   sheet(150,530,780,700,'fix:fix').rot(-2).hit('hook:mess',.1,'thud').move('fix:fix',{r:0},.6,{sfx:null});
   chip('steal this skill, part 1',60,1310).enter('fade',.2);
   stamp('MESS',590,1080,120).enter('slam','hook:mess').exit('pop','fix:fix-0.1');
   stamp('CLEAR',560,1080,120,1).enter('slam','fix:minutes')}},
 {from:'say',chapter:'MESS',build(){
   headline('One voice note',60,335,84).enter('rise','say');
   phone(80,480,400,800).enter('rise','say').rot(-3).sway(.8,1.4);
   bubble('so the launch...',520,500).enter('pop','say:ramble',{p:0});
   bubble('March. No, April',520,650).enter('pop','pile:date',{p:2});
   bubble('about £2,000?',520,800).enter('pop','pile:budget',{p:3});
   bubble('a video!',520,950).enter('pop','pile:three',{p:4});bubble('a party?',765,950).enter('pop','pile:other',{p:5});bubble('ask Sam',520,1100).enter('pop','pile:ideas',{p:6});
   note('example',60,1360).enter('fade','say')}},
 {from:'ask',chapter:'BRIEF',build(){
   headline('Ask *four* things',60,335,88).enter('rise','ask');
   const s=sheet(390,480,300,270).enter('left','ask');s.rot(-4).move('a-0.15',{y:470,s:.82},.4);
   win('Any AI chat',[{prompt:'1',text:'What do I want?',at:'a',cps:26},{prompt:'2',text:'What must be in it?',at:'b',cps:28},{prompt:'3',text:'What did you assume?',at:'c',cps:28},{prompt:'4',text:'What must I still answer?',at:'d',cps:24}],60,790,960,470,'paste your mess first').enter('pop','ask:ai').n.querySelector('.bd').style.cssText+=';font-size:46px;line-height:1.85'}},
 {from:'brief',chapter:'BRIEF',build(){
   headline('Your brief',60,335,96).enter('pop','brief');
   [['WANT','A launch people remember'],['MUST','April date, £2,000 limit'],['ASSUMED','One event, one short video'],['TO ANSWER','Who signs off the budget?']].forEach(([k,v],i)=>line(k,v,490+i*178).enter('rise','brief+'+(.12+i*.16).toFixed(2),{p:i*2}));
   stamp('READY',650,1190,96,1).enter('slam','brief:act');note('example',60,1360)}},
 {from:'boss',chapter:'ONE PAGE',build(){
   headline('The long update',60,335,88).enter('rise','boss');
   for(let i=0;i<9;i++){const e=new El(D('card',`<div style="padding:44px 40px">${Array.from({length:9},(_,j)=>`<div style="height:15px;border-radius:8px;margin-bottom:31px;background:color-mix(in srgb,var(--ink) 17%,transparent);width:${[96,88,99,72,94,90,98,84,60][(j+i*2)%9]}%"></div>`).join('')}</div>`),215+i*9,560+(8-i)*-11+60,560,640);e.rot(((i*37)%7-3)*.9).enter('drop','boss:long'.concat('+',(i*.07).toFixed(2)),{p:i%7,h:300})}
   tag('12','*pages*',380,1120,130).enter('left','boss:update')}},
 {from:'top',chapter:'ONE PAGE',build(){
   const pg=card('',130,345,820,960).enter('pop','top',{sfx:null});
   const sec=(k,v,y,h,c,acc)=>{const e=card(`<div style="padding:24px 30px"><div class="m" style="font-size:29px;color:${acc?'#fff':'var(--soft)'}">${k}</div><div class="h" style="font-size:${acc?54:44}px;margin-top:10px;color:${acc?'#fff':'var(--ink)'}">${v}</div></div>`,180,y,720,h);if(acc)e.n.style.background='linear-gradient(170deg,var(--accent),var(--accent2))';return e.enter('left',c)};
   sec('1  DECISION','Approve £2,000\nby Friday',400,255,'top:decision',1);
   sec('2  FACTS','Venue held until Friday\n60 people invited',690,225,'top:facts');
   sec('3  NEXT','Send invites on Monday',950,165,'top:all');
   stamp('1 PAGE',560,1160,104,1).enter('slam','top:page');note('example',60,1360)}},
 {from:'jarg',chapter:'PLAIN',build(){
   person(300,1330,620).enter('rise','jarg');
   const q=quote('"The API handles the middleware layer..."',470,430,540).enter('pop','jarg:technical');q.n.style.fontSize='50px';
   tag('?','',640,780,230).enter('left','jarg:understands')}},
 {from:'api',chapter:'PLAIN',build(){
   headline('Say it with a *waiter*',60,335,86).enter('rise','api');
   tile('play','ordering app',60,560,360,330).enter('left','api:everyday');tile('doc','payment app',660,560,360,330).enter('right','api:example');
   const path=new El(D(''),120,1262,840,6);path.n.style.background='var(--ink)';path.enter('draw','api:an#2');
   const w=person(230,1266,300).enter('pop','api:api'),tr=card(`<div class="m" style="font-size:30px;padding:12px 20px">order</div>`,178,905).enter('pop','api:waiter',{p:3}),t0=T('api:waiter')+.15;
   const f=t=>{const u=(t-t0)/1.25;return u<0?0:620*(u<1?E.io(u):1)};w.tick((t,q)=>q.x+=f(t));tr.tick((t,q)=>{q.x+=f(t);q.y-=6*Math.abs(Math.sin(t*9))*(f(t)>0&&f(t)<619)});snd(t0,'whoosh',.6,540);snd(t0+1.2,'ding',.8,850)}},
 {from:'mind',chapter:'CHECK',build(){
   headline('Two rules',60,335,96).enter('rise','mind');
   const a=card(`<div style="display:flex;gap:30px;align-items:center;height:100%;padding:0 36px;color:var(--ink)"><span style="color:var(--accent)">${icon('search',130)}</span><div><div class="h" style="font-size:60px">Check it</div><div class="m" style="font-size:30px;color:var(--soft);margin-top:12px">names, dates, numbers</div></div></div>`,60,500,960,260).enter('left','mind:check');
   stamp('WRONG?',690,705,64).enter('slam','mind:wrong');
   card(`<div style="display:flex;gap:30px;align-items:center;height:100%;padding:0 36px"><span style="color:var(--accent)">${icon('lock',130)}</span><div class="h" style="font-size:60px">Keep it private</div></div>`,60,860,960,230).enter('right','priv');
   [['client name',60],['salaries',395],['passwords',700]].forEach(([s,x],i)=>{chip(s,x,1160).enter('pop','priv+'+(.25+i*.12).toFixed(2),{p:i});const b=new El(D(''),x-6,1154,[222,172,192][i],66);b.n.style.cssText+=';background:var(--ink);border-radius:8px';b.origin('0 50%').enter('draw','priv:private+'+(.1+i*.14).toFixed(2),{sfx:'swish'})})}},
 {from:'end',chapter:'YOURS',build(){
   headline('Copy this prompt',60,335,96).enter('rise','end');
   const p=card(`<div style="padding:30px 36px;font:38px/1.5 Mono;letter-spacing:-.02em">Turn this into a short brief. Tell me: what I want, what must be in it, what you assumed, and one question I still need to answer.</div>`,60,475,960).enter('pop','end:prompt').hit('end:post',.05);
   ['mess to brief','one-page update','plain English'].forEach((s,i)=>{const e=card(`<div class="h" style="font-size:36px;text-align:center;padding:40px 8px 44px">${s}</div>`,60+i*326,880,308);e.enter('rise','end:skills+'+(i*.12).toFixed(2),{p:i*2})});
   stamp('FREE',745,690,80,1).enter('slam','end:free');
   sheet(85,1095,300,235,'try:messiest').rot(-3).enter('left','try');
   tag('Start','*today*',430,1120,104).enter('right','try:start');note('links in the post',60,1366).enter('fade','end')}}
]});
