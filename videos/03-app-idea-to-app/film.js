// "Steal this skill": from idea to app. The carried object is one plant app that goes from a dashed outline to a working screen.
const POT=`<svg width="100%" height="100%" viewBox="0 0 200 200"><g stroke="var(--ink)" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"><path d="M100 122C96 84 70 62 38 62 40 96 66 118 100 122Z" fill="#8fa871"/><path d="M100 122C102 74 128 44 166 42 166 86 140 116 100 122Z" fill="var(--good)"/><path d="M100 124C86 84 88 44 104 18 124 48 120 92 100 124Z" fill="#a3ba86"/><path d="M58 122H142L132 188H68Z" fill="var(--accent)"/></g></svg>`;
/** the app on a phone. o.parts: cues for [title, plant, text, button]; without it all show. o.ghost: outline only. o.count: text under the button. o.ugly/o.fix for the before and after */
const app=(x,y,w,o={})=>{const k=w/400,h=800*k,e=new El(D('card'+(o.ghost?' ghost':''),`<div style="position:absolute;left:0;top:0;width:400px;height:800px;zoom:${k}"><div style="position:absolute;left:145px;top:22px;width:104px;height:15px;border-radius:9px;background:${o.ghost?'color-mix(in srgb,var(--soft) 50%,transparent)':'var(--ink)'}"></div>
  <div class="p h" style="position:absolute;left:32px;top:74px;font-size:54px">My plants</div><div class="p" style="position:absolute;left:82px;top:160px;width:230px;height:230px">${POT}</div>
  <div class="p tx h" style="position:absolute;left:0;width:394px;top:415px;text-align:center">Fern is thirsty</div><div class="p bt h" style="position:absolute;display:flex;align-items:center;justify-content:center;border:4px solid var(--ink);color:#fff;background:var(--accent)">Water now</div><div class="ct m" style="position:absolute;left:0;width:394px;top:695px;text-align:center;font-size:32px"></div></div>`),x,y,w,h);
  e.n.style.cssText+=`;border-radius:${50*k}px;border-width:${o.ghost?5:7}px;overflow:hidden`;const P=[...e.n.querySelectorAll('.p')],bt=e.n.querySelector('.bt'),tx=e.n.querySelector('.tx'),ct=e.n.querySelector('.ct'),c=(o.parts||[]).map(T),f=(o.fix||[]).map(T);
  c.forEach((t,i)=>snd(t,'pop',.9,x+w/2,{p:i*2}));if(o.ghost)P.forEach(p=>p.style.display='none');
  const L=(a,b,u)=>a+(b-a)*u;e.tick(t=>{P.forEach((p,i)=>{if(!o.parts)return;const u=(t-c[i])/.35;p.style.opacity=$C(0,1,u*2.5);p.style.transform=`scale(${u<=0?.6:.6+.4*E.back(u)})`});
    const ub=f.length?E.back((t-f[0])/.45):1,uw=f.length?t>=f[1]:1,ur=f.length?E.io((t-f[2])/.45):1,bw=L(112,320,ub),bh=L(40,104,ub);
    bt.style.cssText+=`;left:${197-bw/2}px;top:${L(620,560,ub)}px;width:${bw}px;height:${bh}px;font-size:${L(18,46,ub)}px;border-radius:${L(6,26,ub)}px`;bt.textContent=uw?'Water now':'Submit';
    tx.style.fontSize=L(17,44,ur)+'px';tx.style.color=`color-mix(in srgb,var(--ink) ${L(24,100,ur)}%,var(--paper))`;ct.textContent=o.count?o.count(t):''});return e};
const qa=(t,y,cue,me,p)=>{const e=card(`<div class="h" style="font-size:${me?46:50}px;padding:24px 32px 28px;white-space:nowrap${me?';color:#fff':''}">${t}</div>`,60,y);e.n.style.borderRadius=me?'30px 30px 8px 30px':'30px 30px 30px 8px';if(me){e.n.style.background='linear-gradient(170deg,var(--accent),var(--accent2))';e.b.x=1020-e.n.offsetWidth}return e.enter(me?'right':'pop',cue,{p})};
const row=(k,v,y,h=180)=>card(`<div style="display:flex;align-items:center;height:100%;padding:0 34px"><div class="m" style="width:300px;font-size:33px;color:var(--accent2)">${k}</div><div class="h" style="font-size:48px;flex:1">${v}</div></div>`,60,y,960,h);
const rule=(ic,a,b,y)=>card(`<div style="display:flex;gap:30px;align-items:center;height:100%;padding:0 36px"><span style="color:var(--accent)">${icon(ic,130)}</span><div><div class="h" style="font-size:60px">${a}</div><div class="m" style="font-size:30px;color:var(--soft);margin-top:12px">${b}</div></div></div>`,60,y,960,260);
film({theme:'clay',colors:{accent:'#e5852a',accent2:'#c4661a'},chapters:['IDEA','PLAN','FIX','EASY','CHECK','YOURS'],scenes:[
 {from:'hook',chapter:'IDEA',build(){
   headline('Your app idea',60,345,112);
   const g=app(330,500,390,{ghost:1});tag('?','',445,800,190).exit('pop','start',{dur:.15});
   stamp("DON'T BUILD",150,1060,112).enter('slam','hook:build').exit('pop','start');
   chip('steal this skill',60,1330).enter('fade',.2);
   g.move('start',{x:90},.5);const q=quote('Tell me about your idea...',500,620,500).enter('pop','start:interview',{p:2});q.n.style.fontSize='62px';q.n.style.padding='36px 38px 42px';
   stamp('FIRST',650,920,100,1).enter('slam','start:first')}},
 {from:'one',chapter:'PLAN',build(){
   headline('Three questions',60,335,92).enter('rise','one');
   qa('Who is it for?',475,'one',0,0);qa('People who forget their plants',610,'one:end',1,1);
   qa('What must it do well?',775,'two',0,2);qa('Remind me on the right day',910,'two:end',1,3);
   qa('What can wait?',1075,'three',0,4);qa('Photos and sharing',1210,'three:end-0.05',1,5)}},
 {from:'plan',chapter:'PLAN',build(){
   headline('Your plan',60,335,96).enter('pop','plan');
   [['FOR','Forgetful plant owners'],['MUST','Remind on the right day'],['LATER','Photos and sharing']].forEach(([k,v],i)=>row(k,v,500+i*208).enter('rise','plan+'+(.1+i*.18).toFixed(2),{p:i*2}));
   stamp('1 PAGE',600,1130,110,1).enter('slam','plan:plan');note('example',60,1360)}},
 {from:'paste',chapter:'PLAN',build(){
   headline('Paste. Then watch.',60,335,92).enter('rise','paste');
   app(555,480,430,{parts:['paste:starts','paste:building','paste:building+0.28','paste:building+0.56']}).enter('right','paste');
   const p=card(`<div style="padding:34px 32px"><div class="m" style="font-size:30px;color:var(--accent2)">THE PLAN</div>${[88,70,94,62,80].map(w=>`<div style="height:16px;border-radius:8px;margin-top:30px;width:${w}%;background:var(--ink)"></div>`).join('')}</div>`,75,640,380,400).rot(-4).enter('left','paste');
   p.move('paste:into',{x:580,y:690,s:.5,r:5},.55).exit('fade','paste:builder',{dur:.3});
   chip('AI app builder',90,1120).enter('pop','paste:builder',{p:3});note('example',60,1360)}},
 {from:'brk',chapter:'FIX',build(){
   const t0=T('brk')+.35;app(90,420,440,{count:t=>t<t0?'watered 0 times':'watered 3 times'}).enter('left','brk-0.1');
   const d=new El(D(''),235,985,150,150);d.n.style.cssText+=';border-radius:50%;border:10px solid var(--ink)';d.tick((t,q)=>{const u=(t-t0+.12)/.5;q.o=u<0||u>1?0:1-u;q.s*=.4+u*.9});snd(t0,'tick',1,300);
   tag('1','*tap*',600,560,120).enter('right','brk:something');tag('3','*counted*',560,760,120).enter('right','brk:feels');
   stamp('HUH?',610,980,110).enter('slam','brk:wrong');note('example',60,1360)}},
 {from:'dont',chapter:'FIX',build(){
   headline('Not enough',60,345,100).enter('rise','dont');
   const q=quote('"Fix it!"',190,620,700).enter('pop','dont:fix');q.n.style.fontSize='150px';q.n.style.padding='60px 50px 78px';q.n.style.textAlign='center';
   stamp('TOO VAGUE',330,930,104,1).enter('slam','dont:end+0.02')}},
 {from:'did',chapter:'FIX',build(){
   headline('Say *three* things',60,335,92).enter('rise','did');
   row('I DID','Tapped Water once',500,200).enter('left','did:did');row('I SAW','It counted 3',740,200).enter('left','did:saw',{p:2});row('I EXPECTED','It to count 1',980,200).enter('left','did:expected',{p:4});
   stamp('FOUND IT',590,1185,88,1).enter('slam','did:end+0.15');note('example',60,1360).enter('fade','did')}},
 {from:'look',chapter:'EASY',build(){
   headline('Easy to use',60,335,96).enter('rise','look');
   app(75,475,435,{fix:['thumb:buttons','thumb:words','thumb:read']}).enter('left','look');
   [['Big buttons','thumb:buttons'],['Clear words','thumb:words'],['Text you can read','thumb:read']].forEach(([s,c],i)=>{const e=card(`<div style="display:flex;align-items:center;gap:22px;padding:30px 28px"><span style="color:var(--good)">${icon('check',66)}</span><div class="h" style="font-size:46px">${s}</div></div>`,560,590+i*215,460,150);e.n.classList.add('ghost');e.enter('right','look+'+(.2+i*.1).toFixed(2),{sfx:i?null:undefined}).off(c,'ghost','ding')})}},
 {from:'test',chapter:'CHECK',build(){
   headline('Before you share',60,335,92).enter('rise','test');
   rule('search','Test it yourself','every button, on your phone',490).enter('left','test:test');stamp('OOPS',745,690,72).enter('slam','test:mistakes');
   rule('shield','Ask an expert','before real people rely on it',850).enter('right','money');
   ['money','private data'].forEach((s,i)=>{const c=chip(s,60+i*250,1160);c.n.style.fontSize='44px';c.enter('pop',i?'money:private':'money:money',{p:i*2})})}},
 {from:'end',chapter:'YOURS',build(){
   headline('Copy this prompt',60,335,96).enter('rise','end');
   card(`<div style="padding:28px 34px;font:35px/1.48 Mono;letter-spacing:-.02em">I have an app idea: [your idea]. Interview me one question at a time. Ask who it's for, the one thing it must do well, and what can wait. Then write a one-page plan I can paste into an AI app builder.</div>`,60,470,960).enter('pop','end:prompt').hit('end:post',.05);
   ['idea to plan','fix what’s wrong','easy to use'].forEach((s,i)=>{const e=card(`<div class="h" style="font-size:36px;text-align:center;padding:36px 8px 40px">${s}</div>`,60+i*326,945,308);e.enter('rise','end:skills+'+(i*.12).toFixed(2),{p:i*2})});
   stamp('FREE',770,800,74,1).enter('slam','end:free');
   tag('Start','*today*',150,1125,125).enter('right','try:start');note('links in the post',60,1366).enter('fade','end')}}
]});
