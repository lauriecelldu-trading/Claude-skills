---
name: "fix-and-verify"
description: "Use when someone reports a bug in plain words, such as 'it keeps leaning' or 'it doesn't load', in an app, game, dashboard or bot. Reproduces it, fixes the cause and proves the fix."
---

# Fix and verify

People who build with AI describe what they feel, not what broke. Your job is to turn the feeling into a number, fix the cause, then show the number changed.

## The loop

1. **Repeat it back.** One sentence: what they saw, what they expected.
2. **Turn it into a measurement.** Choose something you can print.

   | They say | Measure |
   |---|---|
   | "It keeps leaning" | Average body angle on a straight run. It should be near zero. |
   | "It doesn't load" | File size, console errors, time to first paint |
   | "The button goes to the wrong page" | Route opened by each button |
   | "It stopped trading oil" | Last signal, last order, contract date, whether the process is running |

3. **Reproduce it.** Run the real code without a screen where possible and record the bad number. If it will not reproduce, say so and ask for a screenshot, device or log. Do not fix a guess.
4. **Find the cause.** Follow the value back to where it first goes wrong. Check recent changes and how two systems touch the same value.
5. **Make the smallest fix.** Change the cause, not the symptom. Leave unrelated code alone.
6. **Measure again.** Same test, before and after.
7. **Check the neighbours.** Run the two or three things most likely to break because of this change.

## Reply like this

> **Fixed:** the skier no longer leans on a straight run.
> **Cause:** the camera tilt was added to the body tilt, so it counted twice.
> **Proof:** average lean went from 11 degrees to 0.4.
> **Please try:** one slow left turn, then one fast one.

The numbers above are an example. Only report figures you measured.

## Rules

- Never say "fixed" without a check you ran. If you could not run one, say "changed, not yet tested".
- After two failed attempts, stop patching. List what you know, what you ruled out and what you need.
- With live money, live customers or live data, test on a copy or in simulation first. Ask before touching the live system.
- When a fix teaches something reusable, offer to add it to the project notes.
