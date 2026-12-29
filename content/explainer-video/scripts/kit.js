// Explainer kit: every picture is a pure function of time, and every cue is tied to a spoken word.
const $C=(a,b,x)=>Math.max(a,Math.min(b,x)),E={out:u=>1-Math.pow(1-$C(0,1,u),3),io:u=>{u=$C(0,1,u);return u*u*(3-2*u)},back:u=>{u=$C(0,1,u);const s=1.6;return 1+(s+1)*Math.pow(u-1,3)+s*Math.pow(u-1,2)},in:u=>Math.pow($C(0,1,u),2.4)};
const rnd=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const EVENTS=[],SCENES=[];let CH=[],cur=null;
const norm=w=>w.toLowerCase().replace(/’/g,"'").replace(/[^a-z0-9'%.$£]/g,'').replace(/[.']+$/,'');
/* time anchors: 'line' 'line:word' 'line:word#2' 'line:end', each with an optional +0.2 or -0.1, or a number of seconds after the scene starts */
function T(a){if(typeof a==='number')return cur.t0+a;const m=String(a).match(/^([\w-]+?)(?::([^+]+?))?(?:([+-]\d*\.?\d+))?$/);if(!m)throw Error('bad cue '+a);
  const L=TIMING.lines.find(l=>l.id===m[1]);if(!L)throw Error('no script line called '+m[1]);let t=L.start;
  if(m[2]==='end')t=L.end;else if(m[2]){const[w,n]=m[2].split('#'),h=L.words.filter(x=>norm(x.w)===norm(w));if(!h.length)throw Error(`"${w}" is not spoken in line "${m[1]}"`);t=h[(n||1)-1].s}
  return t+(m[3]?+m[3]:0)}
const snd=(t,name,v=1,x=540,o={})=>EVENTS.push({t,name,v,x,...o});
const SND={pop:'pop',rise:'soft',left:'whoosh',right:'whoosh',fade:null,slam:'stamp',drop:'thud',draw:'draw',none:null};
class El{constructor(n,x,y,w,h){this.n=n;n.classList.add('el');this.b={x,y,s:1,r:0};if(w)n.style.width=w+'px';if(h)n.style.height=h+'px';this.en=null;this.ex=null;this.mv=[];this.st=[];this.tk=[];cur.node.append(n);cur.els.push(this)}
  rot(r){this.b.r=r;return this}z(i){this.n.style.zIndex=i;return this}origin(o){this.n.style.transformOrigin=o;return this}
  /** pop rise left right drop slam draw fade */
  enter(k,at=0,o={}){const t=T(at);this.en={k,t,d:o.dur||({slam:.22,drop:.36,left:.45,right:.45,draw:.5,fade:.25}[k]||.38),...o};const s=o.sfx===undefined?SND[k]:o.sfx;if(s)snd(t+({slam:.16,drop:.26}[k]||0),s,o.v||1,this.b.x+(this.n.offsetWidth||0)/2,{p:o.p||0});return this}
  exit(k,at,o={}){this.ex={k,t:T(at),d:o.dur||.28};return this}
  /** glide to a new place: {x,y,s,r} */
  move(at,to,d=.5,o={}){this.mv.push({t:T(at),to,d,e:o.ease||'io'});if(o.sfx!==null)snd(T(at),o.sfx||'whoosh',o.v||.6,to.x||this.b.x);return this}
  /** switch a class at a cue, such as on('buy:ninety','hot') or off('l3','ghost') */
  on(at,c,s='tick'){this.st.push({t:T(at),c,v:1});if(s)snd(T(at),s,.7,this.b.x);return this}off(at,c,s='tick'){this.n.classList.add(c);this.st.push({t:T(at),c,v:0});if(s)snd(T(at),s,.7,this.b.x);return this}
  /** a small bounce of emphasis on a word */
  hit(at,a=.07,s='tick'){const t=T(at);this.tk.push((u,q)=>{const v=u-t;if(v>0&&v<.5)q.s*=1+a*Math.sin(v/.5*Math.PI)*(1-v/.5)*2});if(s)snd(t,s,.7,this.b.x);return this}
  sway(a=.6,p=3){this.tk.push((t,q)=>q.r+=a*Math.sin(t*6.283/p));return this}
  tick(f){this.tk.push(f);return this}
  draw(t){const q={...this.b,o:1,sx:1};for(const m of this.mv)if(t>m.t){const u=E[m.e]((t-m.t)/m.d);for(const k in m.to)q[k]+=(m.to[k]-q[k])*u}
    if(this.en){const{k,t:t0,d,h}=this.en,u=(t-t0)/d,e=E.out(u),b=E.back(u);if(u<=0){this.n.style.visibility='hidden';return}
      if(k==='pop'){q.s*=.72+.28*b;q.o=E.out(u*2.2)}else if(k==='rise'){q.y+=(h||60)*(1-e);q.o=e}else if(k==='left'){q.x-=(h||900)*(1-e);q.r-=3*(1-b)}else if(k==='right'){q.x+=(h||900)*(1-e);q.r+=3*(1-b)}
      else if(k==='drop'){q.y-=(h||500)*(1-E.in(u/.72))*(u<.72)-(u>=.72?-10*Math.sin((u-.72)/.28*Math.PI):0);q.o=$C(0,1,u*4)}else if(k==='slam'){q.s*=1+1.5*(1-E.in(u/.72));q.o=$C(0,1,u*2.5)}else if(k==='draw')q.sx=e;else q.o=e}
    if(this.ex){const u=(t-this.ex.t)/this.ex.d;if(u>0){const e=E.in(u);if(this.ex.k==='left')q.x-=1200*e;else if(this.ex.k==='right')q.x+=1200*e;else if(this.ex.k==='pop')q.s*=1-.3*e;q.o*=this.ex.k==='left'||this.ex.k==='right'?1:1-e;if(u>=1)q.o=0}}
    for(const s of this.st)this.n.classList.toggle(s.c,t>=s.t?!!s.v:!s.v);for(const f of this.tk)f(t,q,this.n);
    this.n.style.visibility=q.o<=0?'hidden':'visible';this.n.style.opacity=q.o;this.n.style.transform=`translate(${q.x}px,${q.y}px) rotate(${q.r}deg) scale(${q.s*q.sx},${q.s})`}}
const D=(c,h='')=>{const n=document.createElement('div');n.className=c;n.innerHTML=h;return n};
const PATHS={dollar:'M12 5v14M16 8.5c-1-1.6-7.6-2-7.6 1 0 3.3 7.6 1.6 7.6 5 0 3-7 2.6-8 .7',clock:'M12 6.5V12l4 2',search:'M15.5 15.5 21 21M10.5 17a6.5 6.5 0 1 0 0-13 6.5 6.5 0 0 0 0 13',check:'M5 13l4.5 4.5L19 7',cross:'M6 6l12 12M18 6 6 18',shield:'M12 3 5 6v5.5c0 4.5 3 7.6 7 9.5 4-1.9 7-5 7-9.5V6z',chart:'M4 19h16M6 15l4-5 3 3 5-7',bell:'M6 16V11a6 6 0 0 1 12 0v5l1.5 2h-15zM10 21h4',doc:'M7 3h7l4 4v14H7zM10 11h5M10 15h5',gear:'M12 8.5a3.5 3.5 0 1 0 0 7 3.5 3.5 0 0 0 0-7M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M18.4 5.6l-2.1 2.1M7.7 16.3l-2.1 2.1',spark:'M12 3l2 7 7 2-7 2-2 7-2-7-7-2 7-2z',lock:'M6 11h12v9H6zM8.5 11V8a3.5 3.5 0 0 1 7 0v3',user:'M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8M4.5 20c1-4 4-5.5 7.5-5.5s6.5 1.5 7.5 5.5',play:'M8 5.5v13l11-6.5z',flag:'M6 21V4h11l-2.5 4L17 12H6'};
const icon=(n,s=64,ring=0)=>`<svg class="ic" width="${s}" height="${s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">${ring?'<circle cx="12" cy="12" r="10.6"/>':''}<path d="${PATHS[n]}"/></svg>`;
const em=s=>s.replace(/\*(.+?)\*/g,'<em>$1</em>');
// ---------- building blocks: all take x,y of the top left corner on a 1080 x 1920 page
const headline=(t,x=60,y=330,size=66)=>{const e=new El(D('h',em(t)),x,y);e.n.style.fontSize=size+'px';return e.origin('0 50%')};
const mono=(t,x,y,size=32)=>{const e=new El(D('m',t),x,y);e.n.style.fontSize=size+'px';return e};
const note=(t,x=60,y=1330)=>new El(D('note',t),x,y);
const chip=(t,x,y)=>new El(D('chip',t),x,y);
const iconBox=(n,x,y,s=126)=>new El(D('icbox',icon(n,s*.56)),x,y,s,s);
const card=(html,x,y,w,h)=>new El(D('card',html),x,y,w,h);
const tile=(ic,label,x,y,w=440,h=250,right='')=>new El(D('card tile',`<div class="r">${icon(ic,82,1)}<span>${right}</span></div><div class="l">${label}</div>`),x,y,w,h);
const ticket=(title,x,y,w=880,{stub='IDEA',seal='?',sub=''}={})=>{const h=w*.4;return new El(D('card ticket',`<div class="stub"><span style="font-size:${w*.045}px">${stub}</span></div><div class="body"><div class="h" style="font-size:${w*.082}px">${title}</div><div class="h" style="font-size:${w*.062}px;position:absolute;bottom:9%">${sub}</div>${seal?`<div class="seal ${seal==='✓'?'ok':''}" style="width:${w*.15}px;height:${w*.15}px;font-size:${w*.07}px">${seal}</div>`:''}</div>`),x,y,w,h)};
const tag=(big,small,x=80,y=340,size=150)=>{const e=new El(D('tag',`<div class="in"><b style="font-size:${size}px">${big}</b><span style="font-size:${size*.42}px">${em(small||'')}</span></div>`),x,y);return e.rot(-2.5)};
const stamp=(t,x,y,size=110,acc=0)=>{const e=new El(D('stamp'+(acc?' acc':''),t),x,y);e.n.style.fontSize=size+'px';return e.rot(-7)};
const quote=(t,x,y,w=470)=>new El(D('card quote',t),x,y,w);
/** big number that counts up on a cue */
const stat=(label,x,y,w,color)=>{const e=new El(D('card stat',`<div class="l">${color?`<u style="background:${color}"></u>`:''}${label}</div><b>0</b>`),x,y,w);const b=e.n.querySelector('b');b.textContent='0';
  e.count=(at,to,d=.9,o={})=>{const t0=T(at);e.tick(t=>b.textContent=(o.pre||'')+(to*E.out((t-t0)/d)).toFixed(o.dp||0)+(o.suf||''));for(let i=0;i<8;i++)snd(t0+d*(i/8)**1.6,'tick',.35,x+w/2,{p:i});return e};return e};
/** app or browser window. rows: [{at,text,ghost}] type themselves on their cue */
const win=(title,rows,x=60,y=360,w=960,h=560,side='recreated')=>{const e=new El(D('card win',`<div class="bar">${title}<i>${side}</i></div><div class="bd"></div>`),x,y,w,h),bd=e.n.querySelector('.bd');
  const R=rows.map(r=>{const t0=r.at===undefined?-1:T(r.at),cps=r.cps||24;if(t0>=0)for(let i=0;i<r.text.length;i+=2)snd(t0+i/cps,'key',.5,x+200+i*8);return{...r,t0,cps}});
  e.tick(t=>bd.innerHTML=R.map(r=>{const n=r.t0<0?99:Math.floor((t-r.t0)*r.cps);return `<div><span class="p">${r.prompt===''?'':(r.prompt||'›')+' '}</span>${n<=0?`<span class="g">${r.ghost||''}</span>`:r.text.slice(0,n)+(n<r.text.length+8&&r.t0>=0?'_':'')}</div>`}).join(''));return e};
const days=(list,x=60,y=760,w=960)=>{const g=12,cw=(w-g*(list.length-1))/list.length;return list.map(([m,d,l],i)=>new El(D('card day',`<div class="t">${m}</div><b>${d}</b><i>${l||''}</i>`),x+i*(cw+g),y,cw))};
/** bars: [{label,h,color,ghost,at}] grow from a baseline */
const bars=(list,x=100,y=1130,w=880,o={})=>{const n=list.length,cw=w/n,bw=Math.min(300,cw*.68),base=new El(D(''),x-40,y,w+80,5);base.n.style.background='var(--ink)';base.enter('draw',o.at||0,{sfx:null});
  return list.map((b,i)=>{const e=new El(D(b.ghost?'card ghost':'card',b.ghost?'<div style="font-size:90px;font-weight:800;text-align:center;margin-top:'+(b.h/2-60)+'px">?</div>':''),x+cw*i+(cw-bw)/2,y-b.h,bw,b.h);e.n.style.borderRadius='10px 10px 0 0';if(!b.ghost)e.n.style.background=b.color||'var(--good)';e.origin('50% 100%');const t0=T(b.at);snd(t0,'grow',.8,e.b.x+bw/2);
    e.tick((t,q)=>{const u=E.back((t-t0)/.6);e.n.style.clipPath=`inset(${(1-$C(0,1,u))*100}% -40px -4px -40px)`});const l=mono(b.label,0,y+22,34);l.n.style.width=cw+'px';l.n.style.textAlign='center';l.b.x=x+cw*i;l.enter('fade',b.at);return e})};
/** one bar split in two: price into costs and margin, time into work and waiting */
const split=(frac,a,b,x=60,y=900,w=960,h=190,at=0,at2=0)=>{const l=new El(D('card'),x,y,w*frac,h),r=new El(D('card'),x+w*frac-3,y,w*(1-frac)+3,h);l.n.style.cssText+=';border-radius:12px 0 0 12px;background:repeating-linear-gradient(135deg,var(--mid) 0 14px,color-mix(in srgb,var(--mid) 88%,var(--ink)) 14px 28px)';r.n.style.cssText+=';border-radius:0 12px 12px 0;background:var(--good)';l.origin('0 50%').enter('draw',at);r.origin('0 50%').enter('draw',at2,{sfx:'grow'});mono(a,x+20,y+h+24,34).enter('fade',at);mono(b,x+w*frac+20,y+h+24,34).enter('fade',at2);return[l,r]};
/** drawn line chart. pts in 0..1. cues: [[pointIndex, cue]] draws up to that point by that cue */
const chart=(pts,cues,x=60,y=420,w=960,h=640,o={})=>{const px=pts.map(([a,b])=>[a*w,h-b*h]),e=new El(D('',`<svg width="${w}" height="${h}" style="overflow:visible"><path d="M0 0V${h}H${w}" fill="none" stroke="var(--ink)" stroke-width="4" opacity=".85"/><path class="ln" d="M${px.map(p=>p.map(v=>v.toFixed(1)).join(' ')).join('L')}" fill="none" stroke="${o.color||'var(--accent)'}" stroke-width="11" stroke-linejoin="round" stroke-linecap="round" pathLength="1"/><circle class="dt" r="17" fill="${o.color||'var(--accent)'}" stroke="var(--paper)" stroke-width="6"/></svg>`),x,y,w,h);
  const L=[0];for(let i=1;i<px.length;i++)L.push(L[i-1]+Math.hypot(px[i][0]-px[i-1][0],px[i][1]-px[i-1][1]));const tot=L[L.length-1],K=cues.map(([i,a])=>[L[i]/tot,T(a)]),ln=e.n.querySelector('.ln'),dt=e.n.querySelector('.dt');
  e.at=t=>{let f=K[0][0];for(let i=1;i<K.length;i++)if(t>K[i-1][1])f=K[i-1][0]+(K[i][0]-K[i-1][0])*E.io((t-K[i-1][1])/(K[i][1]-K[i-1][1]));return f};
  e.tick(t=>{const f=e.at(t);ln.style.strokeDasharray=`${f} 2`;let i=1;while(i<L.length-1&&L[i]/tot<f)i++;const u=(f*tot-L[i-1])/(L[i]-L[i-1]);dt.setAttribute('cx',px[i-1][0]+(px[i][0]-px[i-1][0])*u);dt.setAttribute('cy',px[i-1][1]+(px[i][1]-px[i-1][1])*u)});
  /** dashed level across the chart at height v (0..1) */
  e.level=(v,text,at,color='var(--ink)')=>{const l=new El(D('',`<div style="border-top:5px dashed ${color};width:${w}px"></div>`),x,y+h-v*h);l.origin('0 0').enter('draw',at);const c=chip(text,x+w-10,y+h-v*h-68);c.n.style.color=color;c.b.x-=c.n.offsetWidth;c.enter('pop',at,{sfx:null});return l};return e};
// ---------- people: round game pieces, drawn once per colour and placed in perspective
const PEG={};const css=v=>v.startsWith('var')?getComputedStyle(document.body).getPropertyValue(v.slice(4,-1)).trim():v;
function mix(a,b,u){const h=c=>{c=c.replace('#','');return[0,2,4].map(i=>parseInt(c.slice(i,i+2),16))},A=h(a),B=h(b);return'#'+A.map((v,i)=>Math.round(v+(B[i]-v)*u).toString(16).padStart(2,'0')).join('')}
function pegImg(c){if(PEG[c])return PEG[c];const k=document.createElement('canvas');k.width=400;k.height=560;const g=k.getContext('2d'),hi=mix(c,'#ffffff',.42),lo=mix(c,'#2b2015',.42),md=mix(c,'#2b2015',.12);
  let s=g.createLinearGradient(50,0,350,0);s.addColorStop(0,md);s.addColorStop(.3,hi);s.addColorStop(.62,c);s.addColorStop(1,lo);g.fillStyle=s;g.beginPath();g.moveTo(140,200);g.bezierCurveTo(120,300,44,400,44,486);g.bezierCurveTo(44,540,356,540,356,486);g.bezierCurveTo(356,400,280,300,260,200);g.closePath();g.fill();
  s=g.createLinearGradient(0,380,0,535);s.addColorStop(0,'rgba(40,28,15,0)');s.addColorStop(1,'rgba(40,28,15,.26)');g.fillStyle=s;g.fill();
  s=g.createRadialGradient(200,232,20,200,232,92);s.addColorStop(0,'rgba(40,28,15,.4)');s.addColorStop(1,'rgba(40,28,15,0)');g.fillStyle=s;g.save();g.clip();g.fillRect(90,195,220,110);g.restore();
  s=g.createRadialGradient(160,84,8,200,122,112);s.addColorStop(0,hi);s.addColorStop(.5,c);s.addColorStop(1,lo);g.fillStyle=s;g.beginPath();g.arc(200,122,96,0,7);g.fill();return PEG[c]=k}
function drawPeg(g,x,y,h,c,a=1){const w=h*400/560;g.globalAlpha=a*.3;const s=g.createRadialGradient(0,0,0,0,0,1);s.addColorStop(0,'rgba(50,36,18,.95)');s.addColorStop(1,'rgba(50,36,18,0)');g.save();g.translate(x+w*.13,y-h*.03);g.scale(w*.66,h*.12);g.fillStyle=s;g.beginPath();g.arc(0,0,1,0,7);g.fill();g.restore();g.globalAlpha=a;g.drawImage(pegImg(c),x-w/2,y-h*.965,w,h);g.globalAlpha=1}
/** crowd around a round stage. seats:cue fills dashed seats; split:{at,good,d}; wave:[cues]; spin; stage:false hides the podium */
const crowd=(o={})=>{const n=o.n||100,W=1080,Hh=o.h||900,k=document.createElement('canvas');k.width=W;k.height=Hh;k.style.maskImage='linear-gradient(transparent 0,#000 9%,#000 84%,transparent 99%)';const e=new El(k,o.x||0,o.y||430),g=k.getContext('2d'),r=rnd(o.seed||7),P=[];let ring=0,i=0;while(i<n){const R=2.35+ring*.98,m=Math.round(R*5.1);for(let j=0;j<m&&i<n;j++,i++)P.push({a:(j+ring*.5)/m*6.283+(r()-.5)*.1,R:R+(r()-.5)*.24,k:r(),q:r(),i});ring++}
  const inA=o.fill?T(o.fill):-9,dF=o.fillDur||1.2,sp=o.split&&{t:T(o.split.at),g:o.split.good,d:o.split.d||1},wv=(o.wave||[]).map(T);if(o.fill)for(let j=0;j<14;j++)snd(inA+dF*j/14,'pop',.3,200+680*r(),{p:j%7});if(sp)for(let j=0;j<8;j++)snd(sp.t+sp.d*j/8,'tick',.5,200+680*r(),{p:j});wv.forEach(t=>snd(t,'ring',.8));
  const ord=[...P].sort((a,b)=>a.k-b.k);ord.forEach((p,j)=>p.good=j<(sp?Math.round(sp.g*n):0));const B0=css('var(--peg)'),G=css('var(--good)'),X=css('var(--bad)');
  e.tick(t=>{g.clearRect(0,0,W,Hh);const rot=(o.spin??.05)*(t-cur0(e).t0)+.3,cy=o.cam||4.6,cz=9.5,F=980,pj=(x,y,z)=>{const c=.9,s=.436,Y=y-cy,Z=z+cz,yy=Y*c+Z*s*.0,d=Z*c-Y*s,h=Y*c+Z*s;return[W/2+x/d*F,Hh*.44-h/d*F,F/d]};
    const L=P.map(p=>{const a=p.a+rot,x=Math.cos(a)*p.R,z=-Math.sin(a)*p.R;return{p,x,z,s:pj(x,0,z)}}).sort((a,b)=>b.z-a.z);const ell=(R,f)=>{g.beginPath();for(let j=0;j<=60;j++){const a=j/60*6.283,q=pj(Math.cos(a)*R,f,Math.sin(a)*R);j?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1])}g.closePath()};
    for(const w of wv){const u=(t-w)/1.1;if(u>0&&u<1){g.lineWidth=26*(1-u);g.strokeStyle=css('var(--accent)');g.globalAlpha=.75*(1-u);ell(1.3+u*6.5,0);g.stroke();g.globalAlpha=1}}
    let done=o.stage===false;const pod=()=>{done=true;const p=pj(0,0,0);g.save();g.shadowColor='rgba(50,36,18,.35)';g.shadowBlur=30;g.shadowOffsetY=14;ell(1.35,0);const s=g.createLinearGradient(W/2-150,0,W/2+150,0);s.addColorStop(0,mix(B0,'#ffffff',.2));s.addColorStop(1,mix(B0,'#2b2015',.35));g.fillStyle=s;g.fill();g.restore();g.fillStyle=s;for(let j=0;j<10;j++){ell(1.35,j*.045);g.fill()}ell(1.35,.45);g.fillStyle=mix(B0,'#ffffff',.55);g.fill()};
    for(const{p,z,s}of L){if(!done&&z<0)pod();const f=o.fill?(t-inA-p.q*dF)/.35:1,edge=$C(0,1,(9.6-Math.abs(z))/2);if(f<1&&o.fill){g.setLineDash([7,7]);g.lineWidth=2.4;g.strokeStyle='rgba(40,32,20,.55)';g.beginPath();g.ellipse(s[0],s[1],s[2]*.33,s[2]*.15,0,0,7);g.stroke();g.setLineDash([])}
      if(f>0){let c=B0,j=0;if(sp){const u=$C(0,1,(t-sp.t-p.q*sp.d)/.25);c=mix(B0,p.good?G:X,Math.round(u*6)/6);j=p.good?Math.sin(u*Math.PI)*.35:0}for(const w of wv){const u=t-w-(p.R-1.3)/6.5*1.1;if(u>0&&u<.35)j+=.28*Math.sin(u/.35*Math.PI)}const b=E.back(f);drawPeg(g,s[0],s[1]-j*s[2],s[2]*1.22*b,c,edge)}}if(!done)pod()});return e};
const cur0=e=>SCENES.find(s=>s.els.includes(e));
/** one person close up. turn: cue where they walk away grey (or 'good') */
const person=(x,y,h=520,o={})=>{const k=document.createElement('canvas'),w=h*.95;k.width=w;k.height=h*1.12;const e=new El(k,x-w/2,y-h*1.05),g=k.getContext('2d'),c0=css('var(--peg)'),t0=o.turn?T(o.turn):1e9,c1=css(o.to==='good'?'var(--good)':'var(--bad)');if(o.turn)snd(t0,o.to==='good'?'ding':'down',.8,x);
  e.tick((t,q)=>{const u=$C(0,1,(t-t0)/.35);g.clearRect(0,0,k.width,k.height);drawPeg(g,w*.45,h*1.05,h,mix(c0,c1,Math.round(u*8)/8));q.r+=1.1*Math.sin(t*2.4)*(1-u)+(o.to==='good'?0:-7*u);if(o.to==='good')q.y-=40*Math.sin(u*Math.PI)});return e.origin('45% 95%')};
// ---------- film
function film(o){document.body.className=o.theme||'clay';for(const k in o.colors||{})document.body.style.setProperty('--'+k,o.colors[k]);const st=document.getElementById('stage');CH=o.chapters||[];
  const starts=o.scenes.map(s=>{const l=TIMING.lines.find(l=>l.id===s.from);if(!l)throw Error('no script line called '+s.from);return Math.max(0,l.start-(s.lead??.14))});starts[0]=0;
  o.scenes.forEach((s,i)=>{const n=D('scene');n.style.display='block';st.append(n);cur={node:n,els:[],t0:starts[i],t1:starts[i+1]??TIMING.dur,ch:s.chapter,push:s.push??.028};SCENES.push(cur);s.build(cur);n.style.display='none';if(i)snd(cur.t0-.05,'swish',.45)});
  const top=D('');top.id='top';st.append(top);const cap=D('');cap.id='cap';st.append(cap);
  // caption groups of 2 to 4 words: balanced lengths, no lone words, breaks at punctuation
  const M=[],maxC=o.capChars||23;for(const l of TIMING.lines){const w=l.words,n=w.length,len=(i,j)=>w.slice(i,j).map(x=>x.w).join(' ').length,best=Array(n+1).fill(1e9),from=[];best[0]=0;
    for(let j=1;j<=n;j++)for(let i=Math.max(0,j-5);i<j;i++){const c=j-i,L=len(i,j);let k=(L>maxC?(L-maxC)*4:0)+Math.abs(L-16)*.25+(c===1&&n>1?9:0)+(c>4?5:0)+1;const mid=w.slice(i,j-1);if(mid.some(x=>/[.?!]$/.test(x.w)))k+=7;if(mid.some((x,q)=>/[,:;]$/.test(x.w)&&q>0))k+=3;if(j<n&&/^(a|an|the|to|of|and|your|you|is|it's|for|in|at|on)$/i.test(w[j-1].w))k+=2.5;if(best[i]+k<best[j]){best[j]=best[i]+k;from[j]=i}}
    const g=[];for(let j=n;j>0;j=from[j])g.unshift(w.slice(from[j],j));M.push(...g)}
  window.renderAt=t=>{let c=SCENES[0];for(const s of SCENES){if(t>=s.t0)c=s}for(const s of SCENES)s.node.style.display=s===c?'block':'none';const u=(t-c.t0)/(c.t1-c.t0);c.node.style.transform=`scale(${1+c.push*u})`;for(const e of c.els)e.draw(t);
    let g=null;for(const q of M)if(t>=q[0].s-.06)g=q;if(g){const i=M.indexOf(g),end=M[i+1]?Math.min(g[g.length-1].e+.55,M[i+1][0].s-.06):TIMING.dur-.4,a=E.out((t-g[0].s+.06)/.12),b=1-E.in((t-end+.1)/.1);cap.innerHTML=`<div style="opacity:${a*b};transform:translateY(${(1-a)*14}px)">${g.map((w,j)=>`<span class="${w.key?'k':''} ${t>=w.s-.03&&(!g[j+1]||t<g[j+1].s-.03)?'on':''}">${w.w}</span>`).join(' ')}</div>`;const d=cap.firstChild;if(d.offsetWidth>980)d.style.zoom=980/d.offsetWidth}else cap.innerHTML='';
    if(CH.length){const k=CH.indexOf(c.ch),w=560,s=CH.length>1?(w-50)/(CH.length-1):0;top.innerHTML=`<svg width="660" height="60"><rect x="2" y="12" width="50" height="34" rx="5" fill="var(--paper)" stroke="var(--ink)" stroke-width="3"/><rect x="2" y="12" width="14" height="34" rx="4" fill="var(--accent)" stroke="var(--ink)" stroke-width="3"/><path d="M76 29H${76+w-10}" stroke="var(--ink)" stroke-width="3"/>${CH.map((_,i)=>`${i===k?`<circle cx="${100+i*s}" cy="29" r="${17+3*Math.sin(t*4)}" fill="var(--accent)" opacity=".25"/>`:''}<circle cx="${100+i*s}" cy="29" r="${i===k?11:9}" fill="${i<k?'var(--ink)':i===k?'var(--accent)':'var(--paper)'}" stroke="var(--ink)" stroke-width="3" ${i>k?'stroke-dasharray="4 3"':''}/>`).join('')}</svg><div class="m">${c.label||c.ch||''}</div>`}
  };window.EVENTS_=EVENTS.sort((a,b)=>a.t-b.t);window.SC_=SCENES.map(s=>[+s.t0.toFixed(2),+s.t1.toFixed(2),s.ch])}
