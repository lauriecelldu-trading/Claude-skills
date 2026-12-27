---
name: "ux-design-principles"
description: "Use when designing, building, reviewing or improving any website, app, dashboard or component, or choosing design references. Adds UX, accessibility and Apple HIG rules on top of Lumina."
---

# UX Design Principles

Lumina decides how a product looks. This skill decides whether it works: clear, usable, accessible, specific to its subject. Use both. If a Lumina value conflicts with an accessibility rule here, keep the Lumina mood and change the value.

## Workflow

1. **State the job.** One sentence each: who it is for, the single job of this screen, the one thing people should remember.
2. **Choose references.** One strong reference per section, not several loose ones (see Inspiration).
3. **Plan before code.** 4 to 6 named colours with contrast figures, a type scale, a one-line layout, one signature element, one motion moment.
4. **Test the plan for genericness.** Would the same plan come out for a different product? If so it is a default. Revise it using the subject's own materials, language and data.
5. **Build the hero or key screen first**, then work down the page.
6. **Build every state**, not only the happy path: loading, empty, error, success, disabled, focus, long text, no data.
7. **Check** against the list at the end, then remove one thing that adds nothing.

Fix problems in this order: accessibility, interaction, layout, platform conventions, visual craft, polish.

## Apple's eight principles, as questions

| Principle | Ask |
|---|---|
| Purpose | Does the design serve what this screen is for? |
| Agency | Can people explore, skip, undo and recover? |
| Responsibility | Are permissions, data use and costs plain? |
| Familiarity | Do controls behave as people expect? |
| Flexibility | Does it work across sizes, inputs, text sizes and abilities? |
| Simplicity | Has every element earned its place? |
| Craft | Are spacing, alignment, wording and motion finished? |
| Delight | Is there a fitting feeling, not just decoration? |

Familiar components carry navigation and controls. Identity lives in colour, type, imagery, voice and a few defining moments.

## Accessibility

- Text contrast at least 4.5:1. Large text (24px, or 18.66px bold) at least 3:1. Meaningful icons, input borders and chart marks at least 3:1. Compute it from hex values; do not judge by eye.
- Check light and dark modes separately.
- Never use colour alone. Pair profit/loss or error/success with a sign, arrow, icon or word.
- Everything works by keyboard, in visual order, with a visible focus ring. Use `outline`, because Windows high-contrast mode removes `box-shadow`. Sticky bars must not cover the focused element.
- Use real `button`, `a`, `label` and heading elements. Icon-only buttons need an accessible name.
- Dialogs move focus in, keep it in, close on Escape and return focus to the opener. They always have a title.
- Any drag action also has a tap and keyboard route.
- Allow zoom. Size text in `rem` so it scales.

### Safe Lumina pairs (computed)

| Pair | Ratio | Use |
|---|---|---|
| #0A0A0A on gold #C9A961 | 8.8 | Gold button text |
| #FFFFFF on gold #C9A961 | 2.25 | Fails, never use |
| Gold #C9A961 on #0A0A0A | 8.8 | Accent text, dark mode |
| Gold #C9A961 on #FAFAFA | 2.16 | Fails; decoration only |
| Deep gold #7D6226 on #FAFAFA | 5.5 | Accent text, light mode |
| #A3A3A3 on #1A1A1A | 6.9 | Secondary text, dark mode |
| Loss #D07A7A on #141414 | 5.9 | Loss text, dark mode |
| Loss #B85C5C on #141414 | 4.1 | Fails for normal text |
| Gain #5A9B7A on #141414 | 5.6 | Gain text, dark mode |
| Gain #3E7A5B on #FAFAFA | 4.9 | Gain text, light mode |
| Loss #A84B4B on #FAFAFA | 5.3 | Loss text, light mode |
| Navy #1E3A8A on #0A0A0A | 1.9 | Fails; background tint only |
| Border #262626 on #141414 | 1.2 | Dividers only |
| Border #6B6B6B on #141414 | 3.5 | Input borders, dark mode |

## Interaction and touch

- Touch targets 44 by 44px or larger with about 8px between them. Extend the hit area when the icon is smaller.
- Show a response within about 100ms of a tap. Nothing essential may depend on hover.
- One primary action per view. Others are visibly quieter.
- Prefer undo for reversible actions. Confirm only irreversible ones, name what will be lost, and offer Cancel.
- Keep people's place: Back restores scroll, filters and input. Key screens have their own URL.
- Use a modal only for one short, focused task with an obvious way out. Never stack modals.

## Layout

- Start at 375px, then widen. No sideways page scroll.
- Switch layout by available width, not by device name.
- Body text 16px or more, 60 to 75 characters per line on desktop, 35 to 60 on mobile. Inputs at 16px or more, or iOS zooms the page.
- Space within a group is smaller than space between groups. That does more than borders do.
- Use `min-height: 100svh`, not `100vh`, for full-height mobile sections. Pad fixed bars with `env(safe-area-inset-*)` and leave room for the content behind them.
- Reserve space for images and async content so nothing jumps.
- Let long names, IDs and URLs wrap. Test with real, awkward content.

## Navigation

- Phones: up to five top-level destinations, each with an icon and a label. Wide screens: sidebar or top nav.
- Tabs navigate; toolbars and buttons act. Always show the current location.
- Keep navigation in the same place on every page. Separate destructive items such as Delete account.

## Forms

- A visible label on every field. Placeholders are hints, never labels.
- Ask for less. Offer choices over typing, correct keyboard types, autofill and paste.
- Validate when the person leaves a field, not while they first type. Once it shows an error, re-check on input and clear it as soon as it is fixed.
- Put the error beside the field and say how to fix it. For several errors, add a summary that links to each and receives focus.
- Keep Submit enabled and explain what is missing. Disable it only while sending. Never wipe what was typed.
- Accept spaces and hyphens in numbers and codes.

## Loading, empty and error states

- Show structure immediately; use a skeleton when loading takes more than about a second, and real progress when it can be measured.
- Empty: say what belongs here and give the first action.
- Error: what happened, how to fix it, a retry. Errors stay until resolved; only minor confirmations auto-dismiss.
- Live data shows when it was last updated and says when it is stale or disconnected. Do not leave old prices looking live.

## Words

- Buttons say what happens: "Save changes", not "Submit". Keep the same verb through the flow: Publish, then Published.
- One capitalisation style throughout.
- Never invent statistics, testimonials, client logos or performance figures. Use real ones or a clearly marked placeholder.

## Motion

- Motion explains cause, place or status. One orchestrated moment per view; keep frequent actions nearly still.
- Exits are faster than entrances. Animations can be interrupted and never block input.
- Animate `transform` and `opacity`.
- Under reduced motion, also stop autoplay video, parallax and looping effects, and show final values rather than counting up.
- Carousels and moving content need a pause control.
- Scroll reveals must fail visible. Hide content only once JavaScript is running:

```css
.js .reveal { opacity: 0; transform: translateY(24px); }
.js .reveal.visible { opacity: 1; transform: none; }
@media (prefers-reduced-motion: reduce) {
  .js .reveal { opacity: 1; transform: none; transition: none; }
}
```

Add the `js` class to `html` in a small inline script in the head.

### Drawers and sheets

Starting values from Vaul: 500ms with `cubic-bezier(0.32, 0.72, 0, 1)`; close when dragged past 25% of the height or on a quick flick (over 0.4px per ms); add resistance when dragged beyond the limit. Always include a visible close button. Vaul is marked unmaintained by its author, so for new projects check the current shadcn/ui Drawer first; its Base UI version does not use Vaul.

## Glass and Apple style

- Two layers. Content (text, cards, lists, media) is opaque. Glass belongs to the floating functional layer: nav, tab bar, toolbar, sheet, popover.
- Never put glass on cards or list rows, or glass on glass.
- Keep labels on glass monochrome. Tint only the primary action.
- Regular glass, for most uses: about 24px blur, 1.4 saturation, 60 to 80% fill. Clear glass only over photos or video, with about 35% black dimming when the media is bright.
- Provide an opaque version:

```css
.glass {
  background: rgba(10,10,10,.72);
  -webkit-backdrop-filter: blur(24px) saturate(1.4);
  backdrop-filter: blur(24px) saturate(1.4);
  border: 1px solid rgba(255,255,255,.1);
}
@media (prefers-reduced-transparency: reduce), (prefers-contrast: more) {
  .glass { background: #141414; -webkit-backdrop-filter: none; backdrop-filter: none; }
}
```

- Apple's iOS type defaults: body 17pt, minimum 11pt. Do not ship SF Pro as a web font; use the system stack.
- Native apps: use the system components, which supply the material and accessibility behaviour. In Flutter, `liquid_glass_widgets` follows the same layer rules; use its solid style inside scrolling lists.
- Apple revises the HIG. Check the current page before quoting a specific rule.

## Avoiding the generic AI look

Question these when nothing in the product calls for them:

- Near-black with one bright accent, or cream with a serif and terracotta. For Lumina, dark and gold is a deliberate brand choice, so make the layout, imagery and signature element carry the originality.
- An eyebrow label above every heading; 01/02/03 on things that are not a sequence.
- A big number, small label and gradient as the hero.
- Three identical icon cards. Everything rounded, everything in a card, everything fading up.
- Emoji as icons. Use one SVG icon set with a consistent stroke.

Spend the boldness in one place and keep the rest quiet.

## Dashboards and trading screens

- Lead with what needs a decision: open risk, distance to the loss limit, P&L. Detail sits one level down.
- Tabular figures (`font-variant-numeric: tabular-nums`), right-aligned numbers, units and signs shown.
- Line for trend, bar for comparison. Label directly where possible, name the timeframe, and give a table or text summary.
- Do not animate live prices with count-ups. Flash a change briefly, then settle.
- Denser spacing suits working screens. Keep the 120px section padding for marketing pages.
- Simulated or delayed data is labelled as such.

## React with shadcn/ui

- Use an existing component before custom markup, and its variants before custom classes.
- Semantic tokens (`bg-primary`, `text-muted-foreground`), never raw colours in components. Map Lumina to those tokens once.
- Spacing with `gap-*`. Dialog, Sheet and Drawer need a Title. Avatar needs a fallback.
- Settings toggles use Switch; a small option set uses ToggleGroup; a long list uses Combobox.
- Run `npx shadcn@latest info` and `docs <component>` for the project's real setup; APIs differ between base libraries.

## Design file per project

For anything bigger than one page, keep a `DESIGN.md` in the project: product context, tokens, type, spacing, motion, components, do and don't. Read it before each new screen. Page-specific exceptions go in their own section.

## Inspiration

| Need | Site | How to use it |
|---|---|---|
| Hero sections | supahero.io | Screenshot one as the target for composition |
| Text animation | x.com/kawai_design | Copy one pattern, then fit it to the heading |
| React components | 21st.dev | Copy the component prompt or source |
| Animated buttons, menus, backgrounds | originkit.com | Pick one accent; confirm the site still offers these |
| Distinctive open-source fonts | usemodify.com | Display face for headings only |
| Motion-led sites and prompts | motionsites.ai | Adapt a prompt to the brief |

Prompt pattern: "Use this screenshot as the goal for the [section]. Keep my text and brand colours."

Take structure, rhythm and technique from a reference, not its text, logo, images or exact design. Check the licence of any code or font. Read pasted prompts and code before using them, then run the checks below, since showcase pieces often skip accessibility and mobile.

## Reviewing a design

Give a short verdict, then findings from most to least serious. Each has: what is wrong with a number where possible, why it matters, and the exact fix. Say what works and should stay. State what could not be checked, for example contrast from a screenshot. A strong design gets a short review.

## Before delivery

- [ ] The main job is obvious within a few seconds
- [ ] Every text pair computed at 4.5:1 or better (3:1 for large text)
- [ ] Usable by keyboard with visible focus
- [ ] Viewed at 375px and desktop, with no sideways scroll
- [ ] Loading, empty, error and long-text states built
- [ ] Works with reduced motion, and content shows if scripts fail
- [ ] Targets 44px, one primary action per view
- [ ] Glass only on floating controls
- [ ] No invented proof or figures
- [ ] One memorable element, and one unnecessary thing removed

Report what was actually checked. Do not claim a check that was not run.

## Sources

Distilled in original wording from: Cindy Zhu's guide to inspiration sites; dickwu/apple-design-skill; mjmirza/apple-design-system; sdegenaar/liquid_glass_widgets; nextlevelbuilder/ui-ux-pro-max-skill; shadcn-ui/ui; emilkowalski/vaul; superdesigndev/superdesign-skill. Reviewed December 2026.