// VWAP explained with one bitcoin buy. All prices are made up; every VWAP drawn is really calculated from its own prices and volumes.
const coin=(x,y,s=120)=>{const e=new El(D('',`<svg width="${s}" height="${s}" viewBox="0 0 100 100" style="overflow:visible;filter:drop-shadow(0 7px 5px rgba(60,35,5,.28))"><circle cx="50" cy="54" r="46" fill="#b96512"/><circle cx="50" cy="49" r="46" fill="#f39a2f" stroke="#15130f" stroke-width="3"/><circle cx="50" cy="49" r="36" fill="none" stroke="#ffd08a" stroke-width="3"/><g transform="rotate(12 50 49)" fill="none" stroke="#fffaf0" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"><path d="M41 30V68M41 30H53a9 9 0 0 1 0 18H41M53 48a10 10 0 0 1 0 20H41"/><path d="M45 23v7M54 23v7M45 68v7M54 68v7" stroke-width="5"/></g></svg>`),x,y,s,s);return e};
// ----- the balance: one coin at $90k, three at $100k. The balance point of the coins IS the VWAP.
const X0=140,X1=940,BY=950,xOf=p=>X0+(p-90000)/10000*(X1-X0);
function balance(o){const piv=t=>o.slide?.5+.25*E.io((t-T(o.slide))/.8):.5,tilt=t=>{let a=0;if(o.c1)a=-7*E.back((t-T(o.c1)-.3)/.5);if(o.c3)a+=16*E.back((t-T(o.c3)-.45)/.6);if(!o.c1)a=9;if(o.slide)a*=1-E.back((t-T(o.slide)-.15)/.95);return a};
  const at=(px,h,t)=>{const p=xOf(90000+10000*piv(t)),a=tilt(t)*Math.PI/180,d=px-p;return[p+d*Math.cos(a)+h*Math.sin(a),BY+d*Math.sin(a)-h*Math.cos(a),a*57.296]};
  const put=(e,px,h,w,hh)=>e.tick((t,q)=>{const[a,b,r]=at(px,h,t);q.x+=a-w/2-e.b.x;q.y+=b-hh/2-e.b.y;q.r+=r});
  const beam=new El(D('card'),X0-70,BY,X1-X0+140,26);beam.n.style.cssText+=';border-radius:13px;background:var(--ink)';put(beam,(X0+X1)/2,13,X1-X0+140,26);
  const ful=new El(D('',`<svg width="150" height="130" style="overflow:visible"><path d="M75 4L144 124H6Z" fill="var(--accent)" stroke="var(--ink)" stroke-width="5" stroke-linejoin="round"/></svg>`),0,BY+4,150,130);ful.tick((t,q)=>q.x=xOf(90000+10000*piv(t))-75);
  const mk=(px,h,cue,p)=>{const e=coin(0,0,132);e.b.x=px-66;e.b.y=BY-h-66;put(e,px,h,132,132);if(cue)e.enter('drop',cue,{h:230,p});return e};
  mk(X0,92,o.c1);[92,190,288].forEach((h,i)=>mk(X1,h,o.c3&&o.c3+'+'+(i*.16).toFixed(2),i+1));
  const ground=new El(D(''),60,BY+130,960,5);ground.n.style.background='var(--ink)';
  const a=chip('1 at $90,000',60,BY+160),b=chip('3 at $100,000',760,BY+160);if(o.c1)a.enter('pop',o.c1+'+0.3',{sfx:null});if(o.c3)b.enter('pop',o.c3+'+0.4',{sfx:null});return{piv}}
// ----- an example day: price and volume in, true VWAP out
const DAY=(()=>{const n=96,P=[],V=[],W=[];let a=0,b=0;const key=[[0,97.2],[.10,96.4],[.24,98.6],[.36,98.2],[.50,100.2],[.58,99.7],[.70,96.6],[.80,95.4],[.90,95.9],[1,95.2]];for(let i=0;i<n;i++){const u=i/(n-1);let k=1;while(key[k][0]<u)k++;const[x0,y0]=key[k-1],[x1,y1]=key[k],m=E.io((u-x0)/(x1-x0));const p=y0+(y1-y0)*m+.16*Math.sin(i*1.9)+.12*Math.sin(i*3.7+1),v=1+.8*Math.abs(Math.sin(i*.9))+(i<10?1.6:0)+(u>.36&&u<.5?1.3:0);a+=p*v;b+=v;P.push(p);V.push(v);W.push(a/b)}return{n,P,V,W}})();
const Yv=p=>(p-94)/8;
film({theme:'clay',colors:{accent:'#e5852a',accent2:'#c4661a'},chapters:['THE LINE','THE MATHS','WHY CARE','LIMITS','CHECK'],scenes:[
 {from:'hook',chapter:'THE LINE',build(){
   crowd({y:480,h:860,seed:12,wave:['hook:one']});
   ticket('Your bitcoin buy',340,775,400,{stub:'BUY'}).enter('drop','hook-0.15').hit('hook:buy',.1,null);
   coin(655,720,120).enter('pop','hook:bitcoin',{p:4}).sway(3,2);
   tag('1','line pros\n*check*',80,335,150).enter('left','hook:one');note('illustrative').enter('fade',.3)}},
 {from:'name',chapter:'THE LINE',build(){
   headline('VWAP',60,330,200).enter('pop','name:vwap',{p:2});
   [['V','volume','how much traded','what:much'],['W','weighted','bigger trades count more','what:counts'],['A','average','one middle number','what:average'],['P','price','in dollars','what:price']].forEach(([l,a,b,c],i)=>{
     const e=card(`<div style="display:flex;align-items:center;height:100%;padding:0 34px"><b style="font-size:104px;color:var(--accent);width:130px;font-weight:800">${l}</b><div><div class="h" style="font-size:58px">${a}</div><div class="m" style="font-size:29px;color:var(--soft);margin-top:8px">${b}</div></div></div>`,60,590+i*186,960,164);
     e.enter('rise',.55+i*.12,{p:i}).off(c,'ghost',null).on(c,'hot','tick')})}},
 {from:'one',chapter:'THE MATHS',build(){
   headline('Four bitcoin are sold',60,330).enter('rise','one');
   balance({c1:'one:1',c3:'three:3'});note('example prices',60,1372).enter('fade','one')}},
 {from:'plain',chapter:'THE MATHS',build(){
   const h=headline('Plain average: $95,000',60,330).enter('pop','plain');h.exit('fade','vw-0.15',{dur:.12});
   balance({slide:'vw'});
   const m=mono('halfway',470,1190,34);m.enter('pop','plain:average');m.exit('fade','vw',{dur:.15});
   chip('does not balance',345,480).enter('pop','most:most',{p:1}).exit('fade','vw',{dur:.15});
   tag('$97,500','*VWAP*',70,345,132).enter('left','vw:vwap');
   mono('balances here',605,1190,34).enter('pop','vw:$97500',{sfx:'ding'});note('example prices',60,1372)}},
 {from:'why',chapter:'WHY CARE',lead:.12,build(){
   const pts=DAY.P.map((p,i)=>[i/95,Yv(p)]),w=DAY.W.map((p,i)=>[i/95,Yv(p)]);
   const vol=new El(D('',`<svg width="960" height="120">${DAY.V.map((v,i)=>`<rect class="b" x="${i*10}" y="${120-v*26}" width="7" height="${v*26}" fill="var(--ink)" opacity=".16"/>`).join('')}</svg>`),60,900,960,120);
   const cues=[[0,'why'],[16,'why:care'],[50,'above:buyer'],[57,'above:end'],[72,'below:below'],[95,'below:end']];
   const c2=chart(w,cues,60,420,960,600,{color:'var(--ink)'}),c1=chart(pts,cues,60,420,960,600);
   vol.tick((t,q,n)=>{const f=c1.at(t)*96;n.querySelectorAll('.b').forEach((b,i)=>b.style.visibility=i<f?'visible':'hidden')});
   headline('One example day',60,325).enter('rise','why');
   const l1=mono('● price',640,345,32),l2=mono('● VWAP',830,345,32);l1.n.style.color='var(--accent)';l1.enter('fade','why');l2.enter('fade','why');
   person(230,1375,300,{turn:'above:winning',to:'good'}).enter('pop','above:buyer').exit('fade','below:below',{dur:.05});
   stamp('winning',430,1130,84).enter('slam','above:winning').exit('fade','below',{dur:.15}).n.style.cssText+=';border-color:var(--good);color:var(--good)';
   const p2=person(230,1375,300,{turn:'below:losing'});p2.enter('fade','below:below',{sfx:null,dur:.05});
   stamp('losing',420,1130,84).enter('slam','below:losing').n.style.cssText+=';border-color:var(--bad);color:var(--bad)';
   note('made-up prices · grey bars show volume',60,1035).enter('fade','why')}},
 {from:'fair',chapter:'WHY CARE',build(){
   headline('Is this a fair price?',60,330,80).enter('rise','fair');
   ticket('Your bitcoin buy',60,480,960,{stub:'BUY',sub:'$101,000'}).enter('left','fair');
   coin(905,405,130).enter('pop','fair:price',{p:3}).sway(3,2);
   const a=card('<div style="padding:26px 30px;display:flex;justify-content:space-between;align-items:center;height:100%"><span class="m" style="font-size:36px">VWAP</span><span class="h" style="font-size:64px">$97,500</span></div>',60,930,960,130);a.enter('rise','fair:check');
   const b=card('<div style="padding:26px 30px;display:flex;justify-content:space-between;align-items:center;height:100%"><span class="m" style="font-size:36px">you paid</span><span class="h" style="font-size:64px">$101,000</span></div>',60,1085,960,130);b.enter('rise','paid:above').on('paid:paid','hot');
   stamp('+$3,500',560,1225,84,1).enter('slam','paid:more');note('example prices',60,1372).enter('fade','fair')}},
 {from:'big',chapter:'WHY CARE',build(){
   headline('How a fund grades itself',60,330,74).enter('rise','big');
   win('Order report',[{prompt:'',text:'bought    40 bitcoin',at:'big',cps:46},{prompt:'',text:'paid      $97,300 each',at:'big:use',cps:46},{prompt:'',text:'VWAP      $97,500',at:'big:grade-0.2',cps:46}],60,470,960,310,'example');
   coin(110,960,260).enter('drop','big:use',{p:2});
   chip('beat the average by $200 each',60,825).enter('pop','big:grade+0.25',{p:3});
   stamp('GOOD',450,990,155).enter('slam','big:own').n.style.cssText+=';border-color:var(--good);color:var(--good)'}},
 {from:'mind',chapter:'LIMITS',build(){
   card('<div style="padding:26px 32px"><div class="m" style="font-size:27px;color:var(--soft)">KEEP IN MIND</div><div class="h" style="font-size:60px;margin-top:8px">Bitcoin has no closing bell</div></div>',60,335,960).rot(-1.2).enter('drop','mind');
   tile('clock','open 24 hours,\n7 days',60,590,465,270).enter('pop','clock:never',{p:1});const s=tile('gear','you pick\nthe start time',555,590,465,270);s.enter('pop','clock:choose',{p:3}).on('clock:resets','hot');
   // three days of VWAP, each starting again
   const seg=[0,1,2].map(d=>{let a=0,b=0,o=[];for(let i=0;i<30;i++){const g=d*30+i,p=.45+.25*Math.sin(g*.11+d)+.12*Math.sin(g*.31),v=1+.6*Math.abs(Math.sin(g));a+=p*v;b+=v;o.push([(d*320+i*10.6).toFixed(1),(230-a/b*230).toFixed(1)])}return o});
   const e=new El(D('',`<svg width="960" height="260" style="overflow:visible"><path d="M0 245H960" stroke="var(--ink)" stroke-width="4"/>${[320,640].map(x=>`<path class="r" d="M${x-3} 0V245" stroke="var(--accent)" stroke-width="4" stroke-dasharray="9 8"/>`).join('')}${seg.map(o=>`<path class="s" d="M${o.map(p=>p.join(' ')).join('L')}" fill="none" stroke="var(--ink)" stroke-width="9" stroke-linecap="round" pathLength="1"/>`).join('')}</svg>`),60,930,960,260);
   const t0=T('clock'),tr=T('clock:resets');e.tick((t,q,n)=>{n.querySelectorAll('.s').forEach((s,i)=>{const a=i===0?t0:tr+(i-1)*.45,d=i===0?tr-t0:.45,u=$C(0,1,(t-a)/d);s.style.strokeDasharray=u+' 2';s.style.visibility=u>0?'visible':'hidden'});n.querySelectorAll('.r').forEach((r,i)=>r.style.visibility=t>tr+i*.45?'visible':'hidden')});snd(tr,'pop',.8,380,{p:2});snd(tr+.45,'pop',.8,700,{p:4});
   chip('midnight UTC is a common choice',60,1230).enter('pop','clock:resets+0.3',{sfx:null})}},
 {from:'past',chapter:'LIMITS',build(){
   headline('A map of the past',60,330,84).enter('rise','past');
   const pts=DAY.W.slice(0,70).map((p,i)=>[i/69,Yv(DAY.P[i])]);chart(pts,[[0,'past-0.1'],[69,'past:been+0.2']],60,520,580,560);
   const g=card('<div style="font-size:230px;font-weight:800;text-align:center;line-height:545px">?</div>',690,520,330,560);g.n.classList.add('ghost');g.enter('pop','past:not');
   mono('been',300,1115,40).enter('pop','past:been',{p:1});mono('going',795,1115,40).enter('pop','past:going',{sfx:'down'});stamp('not a forecast',330,1215,72,1).enter('slam','past:going+0.15')}},
 {from:'end',chapter:'CHECK',build(){
   headline('Before you click buy',60,335,84).enter('rise','end');
   win('My check',[{prompt:'1',text:'where is VWAP?',ghost:'line',at:'end:check',cps:26},{prompt:'2',text:'am I far above it?',ghost:'price',at:'end:before',cps:30}],60,480,960,300,'example');
   ticket('Your bitcoin buy',60,825,740,{stub:'BUY',sub:'checked',seal:'✓'}).enter('left','end+0.15');coin(830,900,150).enter('pop','end:buy',{p:5}).sway(3,2);
   tag('Save','*this*',70,1155,110).enter('right','save:save');note('education, not financial advice',60,1372).enter('fade','end')}}
]});
