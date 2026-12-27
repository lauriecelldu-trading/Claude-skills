---
name: "flow-game-builder"
description: "Use when designing, building, tuning or modifying a browser game, especially 3D movement games such as snowboarding, surfing, skating, skiing, paragliding or racing."
---

# Flow game builder

Build browser games where moving feels good. The method and the numbers come from studying the code of a finished three.js snowboarding game (one long mountain, summit to village) and from modifying it.

Use the ideas and the tuning values. Make original worlds, characters, names and art: do not copy another game's assets or code.

## 1. Agree the brief

If the user has not said, ask in one go (at most four questions), then build:

- Activity: surf, skate, ski, glide, race, something else
- Feeling: flow, speed, calm, chaos
- Where it starts and where it ends
- Phone, computer or both

Defaults: a 60-second run, no score, keyboard and touch, one player.

Explain things in plain language. The user steers by feel, not by code.

## 2. Build in this order

Do not start a step until the one before it feels right.

1. **Movement** on a plain grey slope
2. **Jumps, landings and crashes**
3. **Camera and sound**
4. **World**: the main line first, then obstacles beside it
5. **Graphics** last

Give the user a playable grey-box version after step 1 or 2. Aim for a short, good run before a big world.

## 3. Design rules

- **Real physics, quietly forgiving.** Start from real gravity, then help the player in ways they will not notice, such as easing a spin toward a clean landing.
- **Score mistakes, don't just fail them.** Turn each landing or hit into a badness from 0 to 1. Small means a wobble; only large means a fall. A second mistake while still wobbling is judged harder.
- **Glancing hits deflect.** Only the head-on part of the speed counts towards a crash.
- **Every advantage has a price.** Crouching is faster but turns less. Powder is softer to land in but slower.
- **Fast restart.** Back in control within 2 seconds of a fall.
- **Never stuck.** Push the player along on flat ground, and find a way out if they stop making progress.
- **A chain of distinct places.** About one new landmark or mood every 10 to 60 seconds, in a fixed order, so a long run stays interesting.
- **Clear main line, risk at the sides.** The middle is safe. Trees, rocks and rails sit beside it.
- **The world does the teaching.** Few words on screen.

## 4. Architecture

Every step, in this order:

1. **Input**: keys, touch, camera or gamepad all become the same few signals (steer, crouch, brake, jump, spin). Game logic never sees the device.
2. **Ground**: height, slope and surface type under the player
3. **Movement**, by state: ground, air, rail, fallen
4. **Collisions**
5. **Events**: `pop`, `lip`, `land`, `fall`, `wobble`. Sound, particles, camera and score listen to these, so physics stays separate from effects.
6. **Camera, then draw**

Also:

- Run physics at a fixed 1/120 s with an accumulator, and cap the time taken from one frame at about 0.1 s.
- Make the world one `height(x, z)` function plus a `surface(x, z)` function. Physics, object placement and graphics all read the same ones.
- Put every setting in one object at the top (`T` below).
- Respect the reduced-motion setting: less camera shake and tilt.

## 5. Starting numbers

Metres, seconds, radians.

| Setting | Start with | Notes |
|---|---|---|
| Gravity | 9.81 | Raise it for a snappier arcade feel |
| Friction | 0.03 packed, 0.05 powder | Multiplied by gravity |
| Air drag | 0.0078 standing, 0.0049 crouched | Multiplied by speed squared; sets top speed |
| Jump | 2.2 to 5 m/s | Charged by holding for about 0.4 s |
| Spin | 7 rad/s | About 400 degrees per second |
| Flip | Only if about 0.8 s of air is left | Prevents impossible flips |
| Hard landing | Badness from 10 to 19 m/s into the slope | Softer in powder: about 13 to 27 |
| Crooked landing | Badness from 0.5 to 1.35 rad off line | Backwards counts as straight |
| Wobble, fall | Above 0.08, above 0.9 | On the 0 to 1 badness scale |
| Tree crash | 3.4 m/s head-on | 5 m/s for other objects |
| Camera | 60 degree view, about 4 to 6 m behind | Widen the view as speed rises |

On a 20 degree slope these give about 73 km/h standing and 92 km/h crouched.

## 6. Tested physics core

This is original simplified code. It was run on a 20 degree slope for top speed, jumping, crooked landing, turning, braking, flat ground and a 6 m drop. Start from it, then adapt it to the activity.

```js
export const T = {
  g: 9.81, friction: { packed: 0.03, powder: 0.05 }, dragStand: 0.0078, dragCrouch: 0.0049,
  steer: 1.6, crouchSteer: 0.78, grip: 8, brake: 7, push: 2.5, pushUntil: 3,
  popMin: 2.2, popMax: 5, popCharge: 0.4, spin: 7,
  hitOk: 10, hitMax: 19, crookedOk: 0.5, crookedMax: 1.35,
  wobbleAt: 0.08, fallAt: 0.9, downTime: 1.5,
};
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const ramp = (a, b, v) => clamp((v - a) / (b - a));
const wrap = (a) => Math.atan2(Math.sin(a), Math.cos(a));
export const newPlayer = (x = 0, z = 0) => ({ x, y: 0, z, vx: 0, vy: 0, vz: 0, heading: 0, air: false, charge: 0, wobble: 0, down: 0, events: [] });
// Heading 0 faces -z. world: { height(x, z), surface(x, z) -> "packed" | "powder" }
// input: { steer: -1..1, crouch, brake, jump: booleans, spin: -1..1 }
export function step(p, input, world, dt) {
  const e = 0.6, h = world.height;
  p.wobble = Math.max(0, p.wobble - 0.9 * dt);
  if (p.down > 0) { p.down -= dt; p.vx = p.vy = p.vz = 0; p.y = h(p.x, p.z); return; }
  if (p.air) {
    p.vy -= T.g * dt;
    p.heading += input.spin * T.spin * dt;
    p.x += p.vx * dt; p.y += p.vy * dt; p.z += p.vz * dt;
    if (p.y <= h(p.x, p.z)) land(p, h, e);
    return;
  }
  const sx = (h(p.x + e, p.z) - h(p.x - e, p.z)) / (2 * e), sz = (h(p.x, p.z + e) - h(p.x, p.z - e)) / (2 * e);
  const n2 = 1 + sx * sx + sz * sz;
  p.heading += input.steer * T.steer * (input.crouch ? T.crouchSteer : 1) * dt;
  p.vx -= T.g * sx / n2 * dt; p.vz -= T.g * sz / n2 * dt;      // gravity along the slope
  const fx = Math.sin(p.heading), fz = -Math.cos(p.heading);
  let along = p.vx * fx + p.vz * fz, across = p.vx * fz - p.vz * fx;
  across *= Math.exp(-T.grip * dt);                            // the edge holds sideways slip
  const v = Math.abs(along), mu = T.friction[world.surface?.(p.x, p.z) ?? "packed"];
  const slow = mu * T.g + (input.crouch ? T.dragCrouch : T.dragStand) * v * v + (input.brake ? T.brake : 0);
  along = Math.sign(along) * Math.max(0, v - slow * dt);
  if (!input.brake && along < T.pushUntil) along += T.push * dt; // never stranded on the flat
  p.vx = along * fx + across * fz; p.vz = along * fz - across * fx;
  const wasY = p.y;
  p.x += p.vx * dt; p.z += p.vz * dt; p.y = h(p.x, p.z);
  const rise = (p.y - wasY) / dt;
  if (input.jump) p.charge = Math.min(1, p.charge + dt / T.popCharge);
  else if (p.charge > 0) { p.vy = Math.max(rise, 0) + T.popMin + (T.popMax - T.popMin) * p.charge; p.charge = 0; p.air = true; p.events.push({ type: "pop" }); return; }
  if (rise < p.vy - T.g * dt - 1.5) { p.y = wasY + p.vy * dt; p.air = true; p.events.push({ type: "lip" }); return; } // ground fell away
  p.vy = rise;
}
function land(p, h, e) {
  p.y = h(p.x, p.z); p.air = false;
  const sx = (h(p.x + e, p.z) - h(p.x - e, p.z)) / (2 * e), sz = (h(p.x, p.z + e) - h(p.x, p.z - e)) / (2 * e);
  const hit = Math.max(0, (p.vx * sx - p.vy + p.vz * sz) / Math.hypot(1, sx, sz)), v = Math.hypot(p.vx, p.vz);
  let off = v > 1.5 ? Math.abs(wrap(p.heading - Math.atan2(p.vx, -p.vz))) : 0;
  if (off > Math.PI / 2) { p.heading += Math.PI; off = Math.PI - off; } // landing backwards is fine
  const bad = Math.max(ramp(T.hitOk, T.hitMax, hit), ramp(T.crookedOk, T.crookedMax, off) * ramp(4, 13, v));
  p.vy = p.vx * sx + p.vz * sz;
  if (bad > T.fallAt || (bad > 0.5 && p.wobble > 0.6)) { p.down = T.downTime; p.events.push({ type: "fall" }); }
  else { if (bad > T.wobbleAt) { p.wobble = Math.max(p.wobble, 0.3 + 0.8 * bad); } p.events.push({ type: "land", bad }); }
}
```

Empty `p.events` after each step once it has been read. Set the player's starting `y` from `height`. The core leaves out trees and rocks, flips, rails and landing assist: add them as the game needs them.

### Adapting it

- **Surfing**: `height(x, z, t)` is a moving wave; the steep face gives the speed.
- **Skating**: low friction, a stronger push, rails and ramps matter most.
- **Gliding**: always in the air; lift grows with speed squared, and diving trades height for speed.
- **Racing**: replace the constant push with a throttle, and lower `grip` to drift.

## 7. Body positioning

A new sport needs its own stance and its own body reading. Swapping the board for skis is not enough: check every place that assumes the old stance.

### How a skier moves

- **Faces the way they go.** Chest and eyes downhill, never backwards. If the physics allows riding tail first, turn the skier round.
- **Legs turn, chest stays quiet.** The skis swing across the hill while the upper body keeps facing roughly downhill (separation).
- **Legs tip more than the chest.** The whole body tips into the turn, then the hips bend so the chest stays more upright over the outside ski (angulation). A stiff, straight lean looks wrong.
- **Outside leg long and loaded, inside leg bent** with its ski slightly ahead.
- **Hands forward and wide**, with a small pole plant as each turn starts.
- **How far to tip** depends on speed and turn: `tan(tip) = v * v / (9.81 * turnRadius)`. A faster or tighter turn needs more tip.
- **How tightly skis carve** depends on their edge angle: turn radius is about `sidecutRadius * cos(edgeAngle)`. Around 16 m is typical for carving skis and 25 m for freeride skis.

Other sports: snowboarders and surfers stand sideways, and look over the front shoulder. Skaters stand sideways and push with one foot. Paraglider pilots sit and shift weight in the harness.

### Reading a player through the camera

- **Learn what straight means for this player.** Take the middle value (median) of their recent near-upright poses, separately for lean and for turn, and measure from that. A tilted laptop must not become a permanent lean.
- **A long turn is not a new straight.** Leave poses far from upright out of that median unless they last over 15 seconds.
- **Expect hidden legs.** At a desk the feet are often out of view. Calibrate that case on its own, because it uses the trunk instead of the feet.
- **Accept every natural way to ask for a turn.** For skiing: leaning, or turning chest and hips. Use the stronger one plus a little of the other. Ignore the first 5 degrees of turning.
- **Mirror the player.** Show their chest turn, lean and arms on the character at about 1.3 times the real size, because small moves are hard to see from behind.
- **Accept small jumps.** A living-room hop is about 10 cm. Ignore a second jump within a second, since it is usually the landing.
- **Match the prompts to the stance**: words, icons and guide figure.

### Test it without a camera

Feed the reader a simulated person and print the steering for each case:

| Case | Expect |
|---|---|
| Standing still, camera tilted 7 degrees, legs hidden | 0 |
| Lean or turn, then straight again | Returns to 0 |
| Turn held for 10 seconds, then straight | Returns to 0 |
| Turn the body 25 degrees right | Clear right turn |
| Quick left and right turns | Equal both ways |
| Hops of 5, 10 and 20 cm, legs shown and hidden | 10 cm and up register once |
| Slow squat | No jump |

## 8. World building

- Draw the main line first as a list of points with a width. Everything else is placed by its distance from that line.
- Keep obstacles at least 20 m from the centre of a fast line, and keep the start area and its camera view clear.
- Scatter in clusters, using noise, instead of evenly. Vary size, rotation and type, and use a fixed random seed.
- Skip steep ground, rock and anything overlapping. Sink objects slightly into slopes.
- Draw many copies with instancing, with simpler versions far away.
- Thin out the density near the edge of the view and use fog to hide the end of the world.
- Add surprise characters who share the run, such as skiers in dinosaur or yeti costumes. Start them 75 m or more ahead, let them ski slower than the player, make them step aside, and wait 7 to 20 seconds before bringing one back.
- For colours that pop, raise saturation in the final picture by about 40 percent on mild colours and less on strong ones. Leave near-white alone so snow stays clean.

## 9. Tuning by feel

Change one setting at a time, then play.

| The user says | Change first |
|---|---|
| Too slow, sluggish | Lower drag, steeper slope |
| Slippery | Raise `grip` |
| Twitchy | Lower `steer`, smooth the input |
| Floaty | Raise gravity, keep jump height by raising the pop |
| Too hard | Raise `hitOk`, `crookedOk` and `fallAt`; widen the main line |
| Boring | Shorten the gap between landmarks; add side risks and jumps |
| No sense of speed | Wider view with speed, wind sound, objects close to the line |
| Always leaning | The learned straight position (section 7), not the physics |
| Doesn't match my body | Which stance the reader assumes, then how much is mirrored |

## 10. Changing an existing game

1. Read the real code and data before promising anything. Packed files may hide compressed code or tables.
2. Reuse the game's own models, textures and placement format.
3. Work on copies. Afterwards check that the old data is unchanged and that the new files still decode.
4. Check number ranges in packed formats: positions stored in 16 bits can overflow outside the original area.
5. Recolour by shifting hue and keeping light and shade, and leave trim alone. Update matching places too: textures, icons, the opening picture and the share image.
6. Publish over the version last read, sending only the files that changed.
7. Check how the engine refreshes moving objects. Some only update objects registered as moving, so new characters stay frozen or invisible until they are added to that list.

## 11. Check before handing over

- Run the physics without graphics: top speed, jump time, a bad landing, braking, flat ground, a big drop, and no invalid numbers
- Open the page, look for errors and play the first 30 seconds where a browser is available
- Test touch controls and a narrow screen
- Say plainly what could not be tested, such as heavy 3D without a graphics card

Finish by telling the user how to play, the two or three settings most worth changing, and one suggested next step.

## Prompt template to offer the user

> Build a browser game where I [activity] from [start] to [finish]. The feeling should be [flow / speed / calm].
> Controls: steer left and right, hold to charge a jump, brake. Add touch.
> Physics: real gravity, friction that changes by surface, crouching is faster but turns less.
> Forgiveness: small mistakes wobble, big ones crash, restart within 2 seconds.
> World: [number] distinct places in order, with obstacles beside a clear main line.
> Start with grey boxes and keep every setting in one list so I can tune it.