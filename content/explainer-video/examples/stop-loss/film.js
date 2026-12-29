// One idea a scene, one hero object (the order ticket) carried through the whole film.
film({theme:'ocean',chapters:['ORDER','STOP','MATHS','LIMITS','PLAN'],scenes:[
 {from:'hook',chapter:'ORDER',build(){
   crowd({y:470,h:860,seed:4,wave:['hook:protect']});
   ticket('Your trade',350,760,380,{stub:'BUY'}).enter('drop','hook-0.1').hit('hook:protect',.12,null);
   tag('1','small\n*order*',90,340,150).enter('left','hook:small');
   note('illustrative').enter('fade',.3)}},
 {from:'name',chapter:'ORDER',build(){
   headline('Stop loss',60,340,92).enter('pop','name:stop');
   ticket('Your trade',100,560,880,{stub:'BUY',sub:'$100'}).enter('left','name');
   iconBox('shield',820,480,170).enter('pop','name:loss').sway(2);
   chip('an order that waits',100,960).enter('pop','name:end-0.1',{p:2})}},
 {from:'how',chapter:'STOP',build(){
   headline('How it works',60,330).enter('rise','how');
   const c=chart([[0,.55],[.10,.62],[.20,.56],[.32,.70],[.42,.60],[.52,.66],[.64,.42],[.74,.30]],[[0,'how'],[5,'say:end'],[7,'drop:sells']],60,480,960,640).enter('fade','how');
   c.level(.62,'buy $100','buy:$100');c.level(.30,'stop $95','say:$95','var(--accent)');
   ticket('Your trade',60,1165,400,{stub:'BUY',sub:'$100',seal:''}).enter('left','buy');
   chip('where I am wrong',510,1200).enter('pop','wrong:wrong',{p:3}).exit('fade','drop:sells-0.15');
   stamp('SOLD',640,1130,86,1).enter('slam','drop:sells');note('example prices',60,1370).enter('fade','buy')}},
 {from:'calm',chapter:'STOP',build(){
   headline('The order decides',60,340,80).enter('rise','calm');
   tile('bell','no panic',90,560,430,300).enter('pop','calm:panic',{p:1});tile('clock','no hoping',560,560,430,300).enter('pop','calm:hoping',{p:4});
   person(540,1360,400,{turn:'calm:hoping+0.35',to:'good'}).enter('rise','calm')}},
 {from:'why',chapter:'MATHS',build(){
   headline('The way back up',60,330).enter('rise','why');
   bars([{label:'lose 5%',h:70,at:'small:lose',color:'var(--bad)'},{label:'need 5.3%',h:74,at:'small:5%#2'},{label:'lose 50%',h:350,at:'big:lose',color:'var(--bad)'},{label:'need 100%',h:700,at:'big:100%',color:'var(--accent)'}],70,1180,940,{at:'why'});
   stamp('x2',620,520,120).enter('slam','big:100%+0.35')}},
 {from:'mind',chapter:'LIMITS',build(){
   card('<div style="padding:26px 32px"><div class="m" style="font-size:27px;color:var(--soft)">KEEP IN MIND</div><div class="h" style="font-size:56px;margin-top:8px">Price can jump</div></div>',60,340,960).rot(-1.2).enter('drop','mind');
   crowd({y:520,h:820,seed:9,fill:'mind',fillDur:1.4,split:{at:'gap:rushes',good:.12,d:.7},wave:['gap:jump']});
   ticket('Stop $95',385,745,310,{stub:'SELL',seal:''}).enter('pop','mind').hit('gap:jump',.14,null);note('illustrative').enter('fade','mind')}},
 {from:'true',chapter:'LIMITS',build(){
   headline('A stop is',60,400,92).enter('rise','true');const a=tile('flag','a plan',90,600,430,340),b=tile('lock','a guarantee',560,600,430,340);a.enter('left','true').on('true:plan','hot');b.enter('right','true').n.classList.add('ghost');
   stamp('NO',680,690,110,1).enter('slam','true:guarantee')}},
 {from:'end',chapter:'PLAN',build(){
   headline('Before you click buy',60,340,80).enter('rise','end');
   win('Trade plan',[{prompt:'1',text:'exit: $95',ghost:'exit',at:'end:exit',cps:20},{prompt:'2',text:'enter: $100',ghost:'enter',at:'end:enter',cps:22}],60,480,960,300,'example').enter('pop','end');
   ticket('Your trade',60,830,700,{stub:'BUY',sub:'$100, stop $95',seal:'✓'}).enter('left','end+0.2');
   tag('Save','*this*',70,1150,110).enter('right','save:save');note('education, not financial advice',60,1372).enter('fade','end')}}
]});
