---
name: "game-look-and-feel"
description: "Use when designing or improving how a game looks, sounds, moves or guides the player: art direction, colour, lighting, animation, camera, sound, music, menus, on-screen prompts, covers."
---

# Game look and feel

Make games that look beautiful, sound alive and are easy to pick up.

These lessons come from studying the code, screens and sound of Chamonix Glide, a skiing remix of Snowbody, a snowboarding game made with Claude. Use the ideas and numbers. Make original art, characters, music and code.

For physics, controls, body tracking and world building, use the `flow-game-builder` skill if it is available. Get movement right first, then use this one.

## 1. Start with one sentence

Write the feeling and the journey in one line. Example: "Drop in above the clouds in bright sun and glide down to a warm village at dusk."

Check every choice against it. If a colour, sound or object does not help that sentence, leave it out.

## 2. The big lessons

1. **Quiet world, bright hero.** The world uses few, soft colours. The character uses the strong ones.
2. **Light tells the story.** Change the light along the journey, not just the scenery.
3. **Everything has weight.** Nothing starts or stops at once. Use springs.
4. **Sound follows the player.** Speed, ground and air change the sound at every moment.
5. **Teach only what is needed.** Show a tip when the player has not done it yet. Hide it once they have.
6. **One big action to start.** The first press plays the game.
7. **Never show an empty screen.** A picture is there at once, while the rest loads.
8. **Reward looking.** Small details far from the main path make a world feel real.

## 3. Colour

- Pick **one family for the world**, about 80 to 90 percent of the picture. Here: snow whites and blues, from `#e4e5e6` through `#8ea3c1` to `#39506e`.
- Give the **hero three or four strong colours** that the world does not use much. Here: turquoise `#22b8c9`, sunny yellow `#ffcb26`, baby pink `#f4b8c8`, and a rainbow scarf.
- Add **one very dark colour** to the hero, such as `#142038` goggles and `#1d2740` boots. Yellow on snow has almost no light-dark contrast (about 1.2 to 1). The dark parts keep the shape readable.
- Save **one warm light colour** for places that matter: windows, lamps, the destination. Warm orange against blue dusk pulls the eye.
- **Shadows are blue, not grey**, under a blue sky.
- Use the hero's colours everywhere: icon, menu figure, cover and share image.
- **Make colours pop** at the end, in the final picture (`POP` in section 10). It lifts mild colours by up to 42 percent, lifts strong ones less, and leaves white alone.
- Check the picture in greyscale. The hero should still be easy to find.

## 4. Light and mood

Tie the time of day to progress. No clock is needed: the light depends on where the player is.

| Part of the run | Sun height | Mood |
|---|---|---|
| Top | 14 degrees, falling to 6 | Bright, crisp, deep blue sky, clear air |
| Middle | 5 degrees | Long shadows, gold edges |
| In the cloud | 3 to 5 degrees | Soft, white, close, quiet |
| Near the end | 2 degrees | Dim, blue, hazy |
| Finish | 1 degree | Dusk, warm windows, thick soft air |

- A **low sun** gives long shadows and shows the shape of the ground. A high sun makes snow and sand look flat.
- **Haze shows distance.** Double it from start to finish. Let it lie low, so mountain tops stay clear and their feet fade.
- Brighten the exposure a little as it gets dark, by about 1 stop in total, so the player can still see.
- Blend between moods slowly, over seconds. Never switch.
- A cloud or tunnel makes a good curtain between two worlds.

## 5. Shape, texture and detail

- **Clear outlines.** The hero should be known from its shadow alone: hat, flying scarf, poles.
- **One moving accent**, such as a scarf or hair, shows speed and wind at all times.
- **Big, medium, small.** Every view needs a large landmark, middle-sized objects and fine detail.
- **Frame the view.** Arches, trees and cliffs around the edges point to where the player should go.
- **Leave marks.** Tracks, spray and footprints show that the player changed the world.
- **Bring it to life.** Animals, smoke from chimneys, birds, other people. Give each a small habit.
- **Match the style.** New objects need the same detail, light and shadow as the old ones. A flat-sided shape beside a detailed one looks unfinished.
- Spend detail near the player. Use simpler copies far away.

## 6. Animation

Use a spring for every body part and for the camera. Two numbers set the character of the move: `freq` (how fast) and `damp` (how much wobble).

| Part | freq | damp | Feels |
|---|---|---|---|
| Chest | 5 | 1 | Heavy, calm |
| Hips, crouch | 9 to 16 | 0.8 to 1 | Quick, strong |
| Head | 9 | 0.95 | Alert |
| Camera follow | 3 to 5 | 1 | Smooth |
| Camera bump on landing | 17 | 0.4 | One quick wobble |

- **Head looks first**, then the chest, then the hips. It makes a character seem to think.
- **Get ready, act, recover.** Crouch before a jump, stretch in the air, soak up the landing.
- **Blend poses by amount**, not on or off. A half-crouch should exist.
- **Break the loop.** Add tiny random changes, so nobody moves the same way twice.
- **Move with ease in and out.** Buttons grow about 7 percent on hover with a slight overshoot, in 0.35 s. Text fades in 0.2 s.

## 7. Camera

- Widen the view with speed: 50 degrees when slow, up to about 74 at full speed.
- Look where the player is going, about 0.6 s ahead. Aim at the ground 12 to 34 m in front, further when faster.
- Turn at no more than about 55 degrees a second.
- Tip the camera slightly into turns, about 4 degrees at most.
- Shake only at high speed and on hard landings, and only a little.
- In the air, keep the landing spot in view.
- Keep the hero low in the picture, so the way ahead is clear.
- If the player's device asks for less motion, turn off shake, tilt and view changes.

## 8. Sound and music

All of it can be made in code, with no files, from filtered noise and simple tones.

**Layers that always run.** Change their volume and tone every frame.

| Layer | How to make it | What changes it |
|---|---|---|
| Wind | Noise through a low filter, 240 to 1,140 Hz | Louder and brighter with speed. Drops at take-off, then builds in the air |
| Soft ground | Low, round noise | Speed, softness |
| Hard ground | Higher, crunchy noise | Speed, hardness |
| Turning | Bright scrape | How hard the player leans |

**Single sounds**

- **Jump:** a 0.05 s puff of noise with a tone falling from 190 to 95 Hz
- **Landing:** a deep tone falling from 135 to 52 Hz, plus noise. Harder means louder and longer. Soft ground sounds lower and duller
- **Passing a tree or rock:** a short whoosh on that side. Great for a feeling of speed
- **Far places:** birds in the forest, bells near the village, every 6 to 19 seconds at random

**Mix**

- Silence is part of it. When the player lifts off, the ground sound stops within about 0.02 s. That quiet makes a jump feel high.
- Muffle everything during a fall and inside cloud or forest.
- Vary pitch and timing a little each time.
- Put a limiter at the end, so many sounds together never crackle.

**Music that calms**

- About 72 beats a minute, in a major key, with soft chords of three notes
- Chords swell over 1.5 s. The melody is simple, with long gaps
- A loop of about 50 seconds or more, so it does not become tiring
- Fade in over about 10 seconds. Keep it well below the effects
- Write a new tune. Do not copy a known one

Browsers block sound until the first press, so start it there. Offer three settings: all sound, no music, silent. Pause the sound when the tab is hidden.

## 9. Screens and guiding the player

**First screen**

- Show a blurred picture at once, then the sharp one, then the live game in the same position. The change should be hard to notice.
- Show three things only: the name, one main way to play, and one line for the other way ("or press any key").
- Any press or click starts the game.
- If loading passes 5 seconds, say so kindly. After about a minute, say what might help.
- Ask for the camera only when the player chooses it. Say what happens to the video.

**Tips during play**

- One tip at a time, two to eight words, starting with an action: "Hold left or right to turn".
- Match the device: keys, touch or body.
- Wait until the player is in control for about 1.5 s. Show a tip only if they have not done that move. Remove it when they do, or after 4 s. Then leave a gap of several seconds.
- Give advanced tips only when they can work, such as when going fast.
- Never cover the hero or the way ahead. Move the words to another corner if the hero comes near.
- `coach` in section 10 does all of this except the moving.

**Text and layout**

- One rounded, friendly typeface with two or three weights
- Size text by the window, never below 12 to 15 pixels
- Dark navy text on bright scenes, about 12 to 1 contrast here. White on mid blue is only about 3.5 to 1, so add a soft shadow or a dark see-through panel
- Test wide, square and tall windows. On tall screens, move the words above or below the hero
- Buttons work with mouse, touch and keyboard
- Meaning never rests on colour or sound alone

**Cover picture**

- One hero in action, large, on one side. The name on the calm side.
- The destination behind, with the warmest light in the picture
- Hero colours against the opposite kind of background, such as turquoise and yellow on purple dusk
- Readable when it is as small as a thumbnail. Make a wide and a tall version

## 10. Tested starter kit

Original code, tested in a browser: springs at 30, 60 and 120 frames a second, tips in five situations, sound levels with everything playing, and the colour step on five colours. Adapt it freely.

```js
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const mix = (a, b, t) => a + (b - a) * t;
const smooth = (a, b, v) => { const t = clamp((v - a) / (b - a)); return t * t * (3 - 2 * t); };

// MOTION. freq: 5 heavy, 9 body, 16 snappy. damp: 1 settles cleanly, 0.4 wobbles.
const spring = (x = 0) => ({ x, v: 0 });
const pull = (s, to, freq, damp, dt) => { s.v += ((to - s.x) * freq * freq - 2 * damp * freq * s.v) * dt; return s.x += s.v * dt; };
const kick = (s, amount) => { s.v += amount; };
const viewAngle = (speed, top = 18) => mix(50, 74, smooth(2, top, speed)); // m/s in, degrees out

// PROMPTS. list: [{ words, after: seconds, when(state), did(state) }], shown one at a time.
function coach(list) {
  const left = list.map(q => ({ ...q })); let now = null, shown = 0, wait = 0;
  return (state, dt) => {
    for (const q of [...left]) if (q.did(state)) { left.splice(left.indexOf(q), 1); if (q === now) { now = null; wait = 0; } }
    if (state.busy) return null;                                   // fallen, in a menu, stopped
    if (now) { if ((shown += dt) > 4) { left.splice(left.indexOf(now), 1); now = null; wait = -6; } return now?.words ?? null; }
    wait += dt; const q = left[0];
    if (q && wait > (q.after ?? 1) && (!q.when || q.when(state))) { now = q; shown = 0; }
    return now?.words ?? null;
  };
}

// SOUND. Everything is made from noise and simple tones; no files. Call after the first press.
function makeSound(ctx) {
  const out = ctx.createDynamicsCompressor(); out.threshold.value = -14; out.ratio.value = 8; out.attack.value = 0.003; out.release.value = 0.2; const safe = ctx.createGain(); safe.gain.value = 0.75; out.connect(safe); safe.connect(ctx.destination); // headroom, so nothing clips
  const gain = (v, to) => { const g = ctx.createGain(); g.gain.value = v; g.connect(to); return g; };
  const filter = (type, f, q, to) => { const b = ctx.createBiquadFilter(); b.type = type; b.frequency.value = f; b.Q.value = q; b.connect(to); return b; };
  const buf = ctx.createBuffer(1, ctx.sampleRate * 4, ctx.sampleRate), d = buf.getChannelData(0);
  for (let i = 0, l = 0; i < d.length; i++) { l += ((Math.random() * 2 - 1) - l) * 0.25; d[i] = l * 1.6; }
  const noise = (to, at = 0) => { const s = ctx.createBufferSource(); s.buffer = buf; s.loop = true; s.connect(to); s.start(at, Math.random() * 3); return s; };
  const effects = gain(1, out), music = gain(0, out);
  const layer = (type, f, q) => { const g = gain(0, effects), b = filter(type, f, q, g); noise(b); return { g, b }; };
  const wind = layer("lowpass", 240, 0.3), glide = layer("bandpass", 700, 0.4);
  const set = (p, v, t) => p.setTargetAtTime(v, ctx.currentTime, t);
  const shape = (g, at, peak, attack, fade) => { g.gain.setValueAtTime(0, at); g.gain.linearRampToValueAtTime(peak, at + attack); g.gain.setTargetAtTime(0, at + attack, fade / 5); };
  const puff = (type, from, to, peak, fade, at, attack = 0.005) => { const g = gain(0, effects), b = filter(type, from, 0.5, g), s = noise(b, at); b.frequency.setValueAtTime(from, at); b.frequency.exponentialRampToValueAtTime(to, at + fade); shape(g, at, peak, attack, fade); s.stop(at + attack + fade * 1.6); };
  const tone = (wave, from, to, peak, fade, at, attack = 0.005, dest = effects) => { const g = gain(0, dest), o = ctx.createOscillator(); o.type = wave; o.frequency.setValueAtTime(from, at); o.frequency.exponentialRampToValueAtTime(to, at + fade); o.connect(g); shape(g, at, peak, attack, fade); o.start(at); o.stop(at + attack + fade * 1.6); };
  return {
    // every frame. speed 0..1, soft 0..1 (loose surface), touching: on the ground
    update(speed, soft, touching) {
      set(wind.g.gain, 0.012 + 0.19 * speed ** 1.6, 0.15); set(wind.b.frequency, 240 + 900 * speed, 0.15);
      set(glide.g.gain, touching ? speed * mix(0.16, 0.22, soft) : 0, 0.015); set(glide.b.frequency, mix(1300, 700, soft) + 700 * speed, 0.05);
    },
    jump(power = 0.5, at = ctx.currentTime) { puff("bandpass", 2100, 900, 0.3 * power + 0.1, 0.05, at, 0.001); tone("sine", 190, 95, 0.3 * power, 0.07, at); },
    land(power = 0.5, soft = 0, at = ctx.currentTime) { tone("sine", mix(135, 100, soft), 52, 0.7 * power, 0.16 + 0.14 * power, at); puff("lowpass", mix(1500, 600, soft), 220, 0.7 * power, 0.14 + 0.2 * power, at); if (soft) puff("lowpass", 1500, 500, 0.3 * power * soft, 0.7, at + 0.03, 0.05); },
    // slow chords that fade in. chords: [[Hz, Hz, Hz], ...], returns the length in seconds
    play(chords, { beats = 8, bpm = 72, at = ctx.currentTime, level = 0.3 } = {}) { const len = beats * 60 / bpm; music.gain.setTargetAtTime(level, at, 3); chords.forEach((c, i) => c.forEach(f => tone("sine", f, f, 0.16, len * 1.4, at + i * len, 1.5, music))); return chords.length * len; },
    turn(musicOn, effectsOn) { set(music.gain, musicOn ? 0.3 : 0, 0.1); set(effects.gain, effectsOn ? 1 : 0, 0.05); },
  };
}

// COLOUR. For the last line of the final shader, on 0..1 display colour: mild colours pop, white stays white.
const POP = `vec3 pop(vec3 c){ c=clamp(c,0.,1.); float hi=max(c.r,max(c.g,c.b)), lo=min(c.r,min(c.g,c.b)), s=(hi-lo)/max(hi,.02);
  c=max(mix(vec3(dot(c,vec3(.2126,.7152,.0722))),c,1.+.42*(1.-.45*s)*smoothstep(.02,.16,s)),0.); return mix(c,c*c*(3.-2.*c),.16); }`;
```

Notes:

- `play` runs the chords once. Call it again just before they end to loop. If the player has turned the music off, do not call it.
- To swing the camera on landing: `kick(bump, -power * 2)`, then `pull(bump, 0, 17, 0.42, dt)` each frame, and add `bump.x * 0.1` to the camera tilt.
- If a slow device gives frames longer than 1/30 s, split them into smaller steps.

## 11. Keep it fast

Beauty that stutters is not beautiful. Aim for 60 frames a second.

- Limit sharpness on high-density screens: a pixel ratio of 1.5 at most, and about 2.3 million pixels in total
- Lower the quality by steps when frames get slow. Cut sharpness, far detail and particles first. Keep the hero and the way ahead
- Bake light that never changes into textures
- Draw many copies in one go, and hide what is out of view
- Load the first view first, and the rest while the player is on the title or the first slope

## 12. When the user says

| The user says | Try first |
|---|---|
| Looks flat | Lower the sun, blue shadows, more haze far away |
| Dull colours | Stronger hero colours, a quieter world, then `POP` |
| Too busy | Remove colours from the world, not from the hero |
| Hard to see the player | Dark accents, a moving accent, clear space around them |
| Feels stiff | Springs, head first, tiny random changes |
| Feels weightless | Deeper landing sound, camera bump, knees that bend |
| Feels slow | Wind, whooshes from passing objects, wider view |
| Feels empty | One landmark, one animal and one sound in each area |
| Confusing | One tip at a time, and only when needed |
| Makes me dizzy | Less shake and tilt, slower camera turns |

## 13. Check before handing over

- [ ] The hero is found in one second, in colour and in greyscale
- [ ] Someone new can start within 5 seconds, without instructions
- [ ] Start, middle and end look and sound different
- [ ] Every action has a sound and a visible response
- [ ] Playable with the sound off
- [ ] Text is readable over the brightest and the darkest scene
- [ ] Wide, square and tall windows work
- [ ] Less-motion setting is respected
- [ ] Everything borrowed is credited
- [ ] Say plainly what could not be tested, such as real speakers, a real camera or a graphics card

## Prompt template to offer the user

> Design the look and feel of my game. The feeling is [calm / fast / funny].
> The journey goes from [place and light] to [place and light].
> World colours: [one family]. Hero: [three bright colours and one dark].
> Sound: [wind, water, city], with [soft / upbeat] music.
> Teach with short tips, one at a time, and hide them once I have learned.
> Show me one finished scene first, then build the rest.