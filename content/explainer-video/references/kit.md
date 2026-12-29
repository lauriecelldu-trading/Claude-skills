# Kit reference

Contents: script format, film, cues, motion, blocks, people, sounds, adding your own

The page is 1080 x 1920. x and y are the top left corner of a block. Safe picture area: x 60 to 1020, y 320 to 1390. Captions sit at y 1428.

## script.txt
`id | Caption text with *key* words | pause after in seconds`. Lines starting with # are ignored. Ids use letters, numbers and dashes. Numbers such as $95, 50% or 100 are read aloud correctly. For names and initials the voice gets wrong, add a line such as `say | VWAP | vee wap`: the caption keeps VWAP, the voice says vee wap.

## film
```js
film({theme:'ocean', colors:{accent:'#2f6fe0'}, chapters:['ORDER','STOP'], capChars:23, scenes:[
  {from:'hook', chapter:'ORDER', label:'optional text at top right', push:.028, build(){ ... }},
]})
```
A scene starts when line `from` is spoken and lasts until the next scene's line. Wrong ids or words stop the build with a clear message.

## Cues
`'buy'` start of that line, `'buy:$100'` when a word is spoken, `'small:5%#2'` the second time it is spoken, `'buy:end'`, and any of these with `+0.2` or `-0.1`. A plain number is seconds after the scene starts.

## Motion (all chain)
- `.enter(kind, cue, {dur, sfx, v, p})`: pop, rise, left, right, drop, slam, draw, fade. Each has its own sound; `sfx:null` silences it; `p` 0 to 7 raises the pitch
- `.exit(kind, cue)`: fade, pop, left, right
- `.move(cue, {x,y,s,r}, seconds)` glides to a place, size or angle
- `.on(cue, class)` and `.off(cue, class)`: `ghost` (dashed, unknown), `hot` (highlighted)
- `.hit(cue, amount)` a bounce of emphasis, `.sway(degrees, seconds)`, `.rot(degrees)`, `.z(order)`
- `.tick((t, state, node) => ...)` for anything else. Use only t, never real time or Math.random, so frames repeat exactly

## Blocks
| Call | Makes |
|---|---|
| `headline(text,x,y,size)` | Big title. *word* takes the accent colour |
| `mono(text,x,y,size)`, `chip(text,x,y)`, `note(text,x,y)` | Label, grey label, tiny source line |
| `ticket(title,x,y,w,{stub,sub,seal})` | The carried object. Height is 0.4 of w. seal '✓' turns green |
| `tag(big,small,x,y,size)` | Black price tag |
| `tile(icon,label,x,y,w,h)`, `iconBox(icon,x,y,size)` | Card with icon, raised icon key |
| `card(html,x,y,w,h)`, `quote(text,x,y,w)` | Free card, speech card |
| `stamp(text,x,y,size,accent)` | Use with `enter('slam',cue)` |
| `stat(label,x,y,w,color).count(cue,to,seconds,{pre,suf,dp})` | Counting number |
| `win(title,[{at,text,ghost,prompt}],x,y,w,h,side)` | Window that types |
| `days([[month,day,label]],x,y,w)` | List of calendar cards. Enter each one |
| `bars([{label,h,color,at,ghost}],x,baseline,w,{at})` | Bars, heights in pixels. Keep them in true proportion |
| `split(fraction,labelA,labelB,x,y,w,h,cueA,cueB)` | One bar in two parts |
| `chart(points 0..1,[[pointIndex,cue]],x,y,w,h)` | Line that draws to each point by its cue. `.level(v,text,cue,color)` adds a dashed level |

Icons: dollar clock search check cross shield chart bell doc gear spark lock user play flag.

## People
- `crowd({n,y,h,seed,fill,fillDur,split:{at,good,d},wave:[cues],spin,stage})`. `fill` fills dashed seats, `split` turns a share green and the rest grey, `wave` sends a ring outwards. Put a small ticket near x 385, y+225 to stand on the podium
- `person(x,y,h,{turn:cue,to:'good'})`: x is the centre, y the feet. Without `to` they grey out and lean away

## Sounds
pop soft tick key whoosh swish stamp thud draw grow ring ding down. Call `snd(seconds,name,volume,x,{p})` for one of your own; use `T(cue)` to get seconds.

## Pictures and screenshots
Put files in a `media` folder beside film.js and use `card('<img src="media/shot.png" style="width:100%">',x,y,w,h)`. Show a source line under it.

## Your own block
`new El(D('card','<b>html</b>'),x,y,w,h)` gives any HTML the same motion and cues.
