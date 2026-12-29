---
name: paper-cut-film
description: Use when making or restyling an animated video, invitation, travel film or title sequence in layered paper-cut style, with ray-traced shadows, bounced light, water, fish, music and matched sound effects.
---

# Paper-cut film

Makes finished MP4 films that look like a hand-cut paper diorama: textured card at real heights, ray-traced soft shadows, one bounce of coloured light, refracting water with swimming fish, pop-up-book motion, an original 6/8 folk score, and a sound effect on each movement. Everything is code, so any scene can be changed and rendered again.

Works for new films and for restyling an existing video ("make this paper cut", "add shadows and lighting", "global illumination", "ray-traced water").

## What is here

| Path | Use |
|---|---|
| `scripts/setup.sh` | Installs libraries, fonts, soundfont. Run once per workspace |
| `scripts/stage.py` | `Scene`, `Panel`, `Film`. Import this one: it brings in the rest |
| `scripts/parts.py` | Ready-made props: fish, turtle, boat, plane, palm, volcano, houses, wine, gelato and more |
| `scripts/core.py`, `paper.c` | The renderer. Rarely needs changing |
| `scripts/score.py`, `sfx.py`, `mix.py` | Music, 45 effects, final mix |
| `examples/starter.py` | Smallest full film, 9:16, two scenes. Copy this to begin |
| `examples/sicily.py` | Nine rich scenes to borrow from: opening envelope, landmarks, kayak, boat party, volcano, brunch table |
| `references/api.md` | Every function, animation kind, height range and sound name. Read it before writing scenes |

## Workflow

1. **Understand the content.** For an existing video, read its length and size with ffprobe, tile one frame per second, and view full-size frames of each scene. Write down every word, date, scene, colour and prop. If the person says the content stays, their wording is fixed: change only style, motion, light, timing and sound.
2. **Set up.** Run `bash scripts/setup.sh`. Make an empty working folder, copy `examples/starter.py` there as `film.py`, and point `SCRIPTS` at this skill's `scripts` folder. Outputs land in the folder you run from.
3. **Plan on the beat.** Give scenes whole beats, normally 8 to 16. At 128 BPM a beat is 0.47 s, so 12 beats is 5.6 s. Leave at least 2 s with all text settled so it can be read. The score uses the same beats, so cuts land on the music by themselves.
4. **Design each scene** as a stack: sky, sun, far shapes, water, coast, props, foreground. Give every place its real landmark, and look up what it looks like if unsure. Take the palette from the person's own video or references and edit `P` in your film file (`P.update(...)`).
5. **Check stills before rendering.** `python3 film.py stills 1.2,4,8.5 check.jpg`, then look at them. Choose one frame mid-entrance, one settled, and one within 0.3 s of a cut for each scene. Fixing a still takes seconds; a full render takes minutes.
6. **Render.** `python3 film.py all` makes the audio, renders scenes in parallel, joins them, and writes a full version and a small one for messaging apps. Allow roughly 0.5 to 1 s per frame per core. If that would pass the command time limit, run `audio`, then `render 0,3` and `render 1,2` in the background, then `join`.
7. **Check the finished file.** Tile one frame per second from the MP4, compare every word with the source, and confirm length and loudness (about -15 LUFS). To fix one scene, `render 4` then `join`: nothing else is drawn again.
8. **Deliver** both files. Say plainly that you measured the sound but could not listen to it, and offer to change the music or an effect alone.

## What makes it look right

- **Height is the style.** Shadows come from height differences, so spread sheets out: 4 to 8 between neighbours, 20 to 40 for heroes. Windows and doors look best cut into the wall with a negative height.
- **Add items from low to high.** Later items overwrite earlier ones, so a low sheet drawn on a high one reads as a hole. That is useful for windows and wrong for props.
- **Keep small text almost flat** (height 0.5). A tall shadow behind small letters makes them hard to read. Big titles can stand 2 to 5 high.
- **Move like paper.** Buildings `fold` up, trees `grow`, props `drop` with a small squash, hills slide. Stagger entrances by half a beat, then keep a gentle idle sway so nothing freezes.
- **Water needs restraint.** If fish turn to mush, lower `s.wat['amp']` to 0.6 or 0.7, make fish larger, and use fewer wave strips. Small ponds need a lower value than open sea.
- **Light tells the time of day.** Change `light` per scene: lower `e` for long evening shadows, cooler `sun` for night. Give lamps, lava and candles a glow with `em`.
- **One movement, one sound.** Use `sfx=` in `add`, or call `s.sfx` at the moment of impact, not the start of the fall. Drops land about 0.3 s after they begin.

## Common problems

| You see | Do this |
|---|---|
| A strip of sky under a hill or volcano | Extend the shape below the layer in front |
| An item peeks out after leaving | Move it further: allow for its full height, including open flaps |
| A flat sheet fills the screen at a cut | Normal for about 0.2 s. Check a frame 0.3 s either side |
| Confetti hides faces or words | Lower `n`, or start it after the text has been read |
| No music | fluidsynth or its soundfont is missing: run setup again. Effects still work |
| Text in the wrong font | Setup did not finish: check `fc-list | grep paper-` |

## Care

Draw original characters and generic landmarks. Do not draw brand mascots or known cartoon characters. Do not carry names, dates or messages from one person's film into another.
