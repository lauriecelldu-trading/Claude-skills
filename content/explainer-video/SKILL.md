---
name: explainer-video
description: Use when making a narrated explainer, how-it-works, tutorial or product video that simplifies an idea, with voice-over, word-by-word captions, clean cards and figures, motion timed to speech, music and sound effects.
---

# Explainer video

Turns an idea into a finished vertical MP4 (1080x1920): a short spoken script, a natural voice, captions that follow each word, simple objects that act out every sentence, quiet music, and a small sound on each movement. You write two files, `script.txt` and `film.js`. Every picture cue points at a spoken word, so changing the script or the voice keeps everything in sync.

Use this for explaining something. For a decorative travel or invitation film in cut paper, a paper style is a better fit.

## The method, in one line

**One hook, one object, one idea a scene, and never a sentence without a matching picture.**

Read `references/craft.md` before writing a script. It holds the script formula, the measured pacing, the sentence-to-picture table and the honesty rules. These matter more than the animation.

## What is here

| Path | Use |
|---|---|
| `scripts/setup.sh` | Installs the voice, fonts and browser control. Run once per workspace |
| `scripts/make.py` | The one command: `voice`, `plan`, `stills`, `all` |
| `scripts/voice.py` | Built-in voices, or timing for a real recording |
| `scripts/kit.js`, `kit.css` | Building blocks, motion, themes, captions, progress track |
| `scripts/audio.py` | Sound effects, music bed, final mix |
| `references/craft.md` | How to simplify, script, pace and picture an idea |
| `references/kit.md` | Every building block, motion and cue |
| `examples/stop-loss/` | A full 37 second film to copy from |
| `examples/vwap-bitcoin/` | A 51 second film with custom drawings: coins, a balance, a calculated chart |

## Workflow

1. **Get the facts right first.** Read the person's source, or research the topic. List the 3 to 6 things a viewer must know. Drop the rest.
2. **Write the script** using `references/craft.md`. Aim for 90 to 170 words (35 to 60 seconds). Show it to the person if the claims are sensitive or the message is theirs to approve; otherwise carry on.
3. **Set up.** Run `bash scripts/setup.sh`. Make a folder for the film, and copy `examples/stop-loss/script.txt` and `film.js` in as a start.
4. **Voice.** `python3 scripts/make.py voice`. Default is `af_heart`. British options are `bf_emma` and `bm_george`; other American ones are `af_bella`, `am_michael`, `am_puck`. For the person's own voice, they record the script as written and you run `voice --recording file.wav`.
5. **Build scenes** in `film.js`, using `references/kit.md`. Run `make.py plan` to see each scene's length and words. Keep scenes to 3 to 6 seconds, with a new movement every 1 to 1.5 seconds.
6. **Look at stills.** `make.py stills 1,4,7 check.jpg`. Take one frame near the start of each scene and one near its end, because items that arrive later can cover earlier ones. Fix overlaps, empty lower halves and cut-off text.
7. **Render.** `make.py all "file name"`. About 1.5 to 2 seconds of work per second of film on two cores.
8. **Check** the finished file: compare on-screen words and numbers with the script and the source, and confirm length and loudness (about -14 LUFS). You cannot hear the result, so say so and offer to change the voice, speed, music level or a single effect.

## Look

- Calm warm or cool neutral background, near-black ink, **one accent colour**. Green means good, grey means gone. Nothing else is coloured.
- Two typefaces: a chunky friendly sans for ideas, a typewriter face for labels.
- Thick outlines, soft shadows, slight tilts of 1 to 3 degrees. Objects feel like printed cards on a desk.
- Dashed grey outline means empty or not yet known. It turns solid when the voice says it. This is the simplest way to show progress.
- Leave the top 11% and bottom 20% clear: apps put buttons there.
- Themes: `clay`, `ocean`, `berry`, `forest`, `dark`. Pass `colors:{accent:'#...'}` for a brand.

## Your own identity

Give each creator their own hero object, theme and voice. Do not copy another creator's script, handle, mascot or logo, and do not imitate a real person's voice. Photos of real people need permission or a licence, and a visible credit. Plain figures usually explain better anyway.
