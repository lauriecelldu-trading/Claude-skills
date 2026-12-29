# API reference

Contents: units, Art, Group drawing, props, Scene, Panel, Film, score, sound effects

## Units
Design units: 720 wide for a 1080 px film (1.5 px per unit), origin top left, y down. `DW`, `DH` hold the size. `B` is one beat in seconds. Set `PAPER_SIZE` and `PAPER_BPM` in the environment before importing `stage`. Both sides of `PAPER_SIZE` must divide by 6. Tested at 1080x1632 and 1080x1920.

## Art: cutting sheets
`a=Art()` then chain, then `g=a.bake()`. Colours are names from `P` or hex without `#`.
- `at(dz, em=0)` starts a new sheet at height dz; negative dz is a cut-out; em makes it glow (0.1 to 1.4)
- `rect(x,y,w,h,c,r=0)`, `circ(x,y,r,c)`, `ell(x,y,rx,ry,c,rot=0)`, `poly(points,c)`, `arch(cx,base,w,h,c)`, `dome(cx,base,r,c)`
- `path('M.. L.. Q.. C.. Z',c)` with absolute commands and spaces between numbers; `line(path,c,width)`
- `text(string,x,baseline,size,c,font,al='l'|'c'|'r')`; `capsize(font,cap_height)` gives the size. Fonts: `anton400`, `dmsans500`, `dmsans700`, `crimson600` (italic)
- `push(x,y,k,r)` and `pop()` for a local transform; `clear(fn)` erases what fn draws from the current sheet

Colours: PINK YEL GOLD RED DK CREAM PEACH SALMON BLUE LBLUE PLUM DPLUM GRN DGRN LGRN BROWN MINT MAG SAND DSAND SKIN SKIN2 CORAL NAVY MBLUE WINE GREY WHITE

## Drawing groups
- `draw(g,z,dx,dy,rot,sx,sy,piv,fold,foldx,op,em)`: `fold` stands the sheet up about its bottom edge, in radians
- `proto(fn)` authors a prop around (0,0); `put(prop,x,y,z,rot=,sx=,sy=,op=)` places it. Negative sx mirrors it
- `letters(text,x,baseline,cap,c,w,al=)` gives one group per letter; `label(...)` gives one flat line. `w` squeezes to a width

Useful heights: sky 0, sun -3 to -11, clouds 3 to 12, far hills 4 to 9, buildings 9 to 18, props 20 to 40, panel 34, panel title 38, transitions 56 and up. Underwater is -30 to -9.

Easing: `eo` (ease out), `eio` (smooth), `back` (overshoot), `cl` (clamp).

## Props in parts.py
`lemon cloud bird puff plane sail turtle dolphin palmT palmF grapes bottle wglass cone(3 colours) spritz` are called to make a prop. `fishp(body,stripe,fin,kind 0/2/3)` with `putfish(F,x,y,z,t,k,d)`. `volcano(a,cx,top,base,halfwidth)`, `house(...)`, `town(base,x,k)`, `sunparts(x,y,r)`, `person(a,x,y,cap,shirt,skin)`, `scallop(...)` for cloud edges. `scooter()` is in stage.py.

## Scene
Subclass and write `build(self)`. Class settings: `sky`, `sky2` (two cloud-sheet colours), `floor` (bottom of the picture, default 719), `bloom`, and `light=dict(l=(x,y) towards the light, e=steepness 0.7 to 1, sun=, amb=, amb2= rgb)`.
- `skybase(sun=(x,y,r), header=True)`, then far shapes, then `sea(y0, fish=4, seed=1, sz=1, turt=False)`, then everything above water. One `sea` per scene. Afterwards `s.wat['amp']` sets the wave strength
- `add(group or list, z, kind, t0, dur, idle=lambda t:dict(dx,dy,rot,sx,sy), sfx=name, v=volume, h=distance)`. Kinds: `fold grow pop drop left right up`, or None for already there. A list is staggered
- `fn(lambda t: ...)` for free animation. `t` is seconds since the scene began. Draw nothing when it is too early
- `sfx(t,name,x,volume,**options)`; x sets the stereo position
- `squig([(x,y,waves)])`, `puffs(x,y,n,k)`, `splash(x,y,t0,n,k)`, `confetti(t0,x,y,n)`, and `s.rip.append((x,y,t0,strength))` for ripples

## Panel
`Panel(title, sub, pill, date, steps=[labels], index=i, y=719, bg='DK', tc='YEL', ink='CREAM', marker=prop)`. Needs about 370 units below y. The marker rides from the last step to this one. The final scene's panel stays up.

## Film
`Film([(SceneClass, beats, Panel or None, transition, full_frame)], score=fn(end_beat,seconds), name=, tail=1.4, music=1.0, header_=(left,right), sheet_cols=(4 colours))`. Transition: `up down left right` or None. `full_frame=True` sweeps over the panel too.
Commands: `info`, `stills times out.jpg scale`, `audio`, `render ids`, `join`, `all`.

## Score
`compose([(start_beat,'Am E Am E',major,'c b a g',volume,feel)], end, seconds, intro=, programs=, button=True)`. One chord and one motif per 2 beats, so a 12-beat scene needs 6 of each. Pass `''` for minor and `1` for major. Feels: `full light pizz soft party drive`. Motifs `a` to `j`. Chords: Am A Dm D E F G C Em F#m. `programs={channel:(GM program,volume,pan)}` swaps instruments: 0 lead, 1 guitar, 2 accordion, 3 bass, 5 pizzicato, 6 glockenspiel, 7 soft lead, 8 strings. The rhythm is always 6/8.

## Sound effects
Paper: `flip unfold slide sweep rattle snap cloth leaf pop pops(cnt,dtt) thud whoosh`
Water: `lap splash paddle bubbles sail dolphin`
Food and drink: `clink glass cup plate cork pour fizz plop ting`
Travel: `engine(d) scooter(d) horn jet(d,dirn) roll whirr(d)`
Nature: `gull coo goat elephant rumble(d) step`
Party: `popper cheer spark shimmer twinkle bell`
`p` picks the pitch for `pop` and `plop`; `d` is a length in seconds. To add one, write another branch in `fx` in sfx.py and give it a level in `G`.
