---
name: "lumina-design"
description: "Use when building a webpage, landing page, React component, portfolio or product page in Lumina, a sleek, luxury-minimal design system by Lauriecell Du. Skip it if another style is requested."
---

# Lumina Design System

**Core Philosophy:** *Invisible technology. Visible craft. Effortless flow.*

Lumina is a synthesis of Apple's precision + Framer's animation fluidity + luxury web minimalism. Every element earns its place. Motion guides — never demands. Whitespace is architecture.

---

## 1. BEFORE CODING — DESIGN INTENT

Ask yourself (or the user if unclear):
- **Audience**: who is this for? (tech-savvy, luxury buyer, creative professional?)
- **Mood**: Cold & authoritative? Warm & approachable? Cinematic? Futuristic?
- **Hero focus**: What is the ONE thing the user should remember?
- **Light or Dark**: Default to dark for luxury/tech, light for editorial/lifestyle

Commit to the direction before a single line of code. Lumina is intentional, never accidental.

---

## 2. VISUAL SPECIFICATIONS

### Color System

| Role | Light Mode | Dark Mode |
|---|---|---|
| Background | `#FAFAFA` (warm white) | `#0A0A0A` (deep black) |
| Surface | `#FFFFFF` + 1px `#E5E5E5` border | `#141414` + 1px `#262626` border |
| Text Primary | `#111111` | `#F5F5F5` |
| Text Secondary | `#666666` | `#A3A3A3` |
| Accent (pick ONE) | Champagne `#C9A961` | Deep Blue `#1E3A8A` |
| Glass Surface | `rgba(255,255,255,0.06)` + backdrop-blur | `rgba(0,0,0,0.4)` + backdrop-blur |

**Rules:**
- One accent color per project. Never two.
- Champagne `#C9A961` as text only on dark backgrounds. On light backgrounds use its deeper shade `#7D6226` for text (5.5:1). Navy `#1E3A8A` is unreadable as text on near-black (1.9:1).
- Backgrounds should be near-black or near-white — no midtones as base.
- Subtle color shifts for elevation, NOT heavy drop shadows.
- Glass/blur effects: `backdrop-filter: blur(12px)` for floating nav, sheets and modals only. Content cards stay opaque.

### Typography

| Scale | Size | Weight | Tracking | Line Height |
|---|---|---|---|---|
| Display | 72–96px | 700 | -0.03em | 1.05 |
| Headline | 36–52px | 600 | -0.02em | 1.1 |
| Subhead | 20–28px | 400 | -0.01em | 1.3 |
| Body | 16–18px | 400 | 0 | 1.65 |
| Label/Micro | 11–13px | 500 | 0.1em uppercase | 1.4 |

**Font choices (prioritise in order):**
1. `'Inter var'`, `'Inter'` — clean, modern, legible
2. `'DM Sans'` — slightly warmer alternative
3. `'Helvetica Neue'`, `'Helvetica'` — ultra-pure Swiss precision
4. For editorial/luxury: `'Playfair Display'` for display + `'Inter'` for body (high contrast pairing)
5. NEVER: Arial, Roboto, Open Sans as primary display

Load via Google Fonts or system stack. SF Pro references are Apple-only.

### Spacing System (8px base grid)

| Token | Value | Use |
|---|---|---|
| `--space-xs` | 8px | Tight internal gaps |
| `--space-sm` | 16px | Between inline elements |
| `--space-md` | 24px | Card padding, component gaps |
| `--space-lg` | 48px | Section sub-groups |
| `--space-xl` | 80px | Section padding mobile |
| `--space-2xl` | 120px | Section padding desktop |
| `--space-3xl` | 200px | Breathing room between major sections |

**Max-widths:**
- Reading content: `900px`
- Standard layout: `1200px`  
- Visual/hero: `1400px`
- Edge-to-edge full bleed: `100vw` (images, hero backgrounds)

### Border Radius

| Element | Radius |
|---|---|
| Cards, surfaces | `16–20px` |
| Buttons | `10–12px` or `9999px` (pill) |
| Images | `12–16px` |
| Tags/badges | `9999px` (always pill) |
| Input fields | `10px` |
| Text | Always `0` — never round text |

---

## 3. ANIMATION SYSTEM

### Core Easing Curves

```css
/* Lumina standard eases — copy-paste these */
--ease-out-expo:    cubic-bezier(0.16, 1, 0.3, 1);      /* page load, dramatic entries */
--ease-out-smooth:  cubic-bezier(0.25, 0.46, 0.45, 0.94); /* scroll reveals */
--ease-out-material: cubic-bezier(0.4, 0, 0.2, 1);       /* hover states */
--ease-sharp:       cubic-bezier(0.87, 0, 0.13, 1);       /* page transitions, clips */
```

Never use `ease-in-out` (too mechanical). Never use `linear` except for looping animations.

### Animation Reference Table

| Moment | What animates | Duration | Easing | Notes |
|---|---|---|---|---|
| Page load | `opacity 0→1` + `translateY(20px→0)` | 800ms | `--ease-out-expo` | Stagger children 80ms apart |
| Scroll reveal | `opacity 0→1` + `translateY(40px→0)` | 600ms | `--ease-out-smooth` | Trigger at 15% above fold |
| Hover — card | `scale(1.02)` + subtle shadow | 300ms | `--ease-out-material` | GPU: transform only |
| Hover — button | `scale(1.03)` + `translateY(-2px)` | 250ms | `--ease-out-material` | No background flash |
| Press — button | `scale(0.97)` | 100ms | `ease-out` | Immediate tactile feel |
| Image — hover | Inner image `scale(1.06)` | 600ms | `--ease-out-smooth` | Clip to card container |
| Nav on scroll | `backdrop-blur` appears + `opacity` | 300ms | `--ease-out-material` | Add class via scroll JS |
| Text reveal | Lines `translateY(100%→0)` from clip | 700ms | `--ease-out-expo` | 100ms stagger per line |
| Page transition | `clip-path` wipe or `opacity` fade | 400ms | `--ease-sharp` | Keep simple |

### Scroll Reveal Pattern (CSS + Intersection Observer)

```css
.reveal {
  opacity: 0;
  transform: translateY(40px);
  transition: opacity 600ms var(--ease-out-smooth),
              transform 600ms var(--ease-out-smooth);
}
.reveal.visible {
  opacity: 1;
  transform: translateY(0);
}
/* Stagger children */
.reveal:nth-child(2) { transition-delay: 80ms; }
.reveal:nth-child(3) { transition-delay: 160ms; }
.reveal:nth-child(4) { transition-delay: 240ms; }
```

```js
const observer = new IntersectionObserver(
  (entries) => entries.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('visible'); }
  }),
  { threshold: 0.12, rootMargin: '0px 0px -60px 0px' }
);
document.querySelectorAll('.reveal').forEach(el => observer.observe(el));
```

### Signature Lumina Interactions

1. **The Breath** — Hero imagery has a slow living pulse:
   ```css
   @keyframes breath { 0%,100% { transform: scale(1); } 50% { transform: scale(1.04); } }
   .hero-image { animation: breath 20s ease-in-out infinite; }
   ```

2. **Text Line Reveal** — Lines emerge from hidden containers:
   ```css
   .line-wrap { overflow: hidden; }
   .line-wrap span { display: block; transform: translateY(100%); transition: transform 700ms var(--ease-out-expo); }
   .line-wrap.visible span { transform: translateY(0); }
   ```

3. **Image Parallax** — Images scroll at 0.8x speed (use with Framer Motion's `useScroll` or plain JS):
   ```js
   window.addEventListener('scroll', () => {
     const y = window.scrollY;
     document.querySelectorAll('.parallax-img').forEach(el => {
       el.style.transform = `translateY(${y * 0.15}px)`;
     });
   });
   ```

4. **Glass Nav** — Activates on scroll:
   ```css
   nav { position: fixed; top: 0; z-index: 100; transition: background 300ms var(--ease-out-material); }
   nav.scrolled { background: rgba(10,10,10,0.7); backdrop-filter: blur(16px); -webkit-backdrop-filter: blur(16px); border-bottom: 1px solid rgba(255,255,255,0.06); }
   ```

5. **Horizontal Scroll Section** — Sticky container with scroll-linked X offset:
   ```css
   .h-scroll-outer { height: 300vh; position: relative; }
   .h-scroll-sticky { position: sticky; top: 0; height: 100vh; overflow: hidden; }
   .h-scroll-track { display: flex; width: max-content; transition: transform 0ms linear; }
   /* Drive with useScroll or scroll event listener */
   ```

---

## 4. LAYOUT PATTERNS

### Hero Section
```
- Height: 100vh
- Content: centered, max-width 860px
- Elements: eyebrow label (micro) → large display headline → subhead → single CTA
- Background: solid deep color OR gradient mesh OR full-bleed image with overlay
- Padding: 0 (full-bleed), safe area insets applied to content
```

**Hero gradient mesh (CSS):**
```css
.hero { background: radial-gradient(ellipse at 20% 50%, rgba(201,169,97,0.12) 0%, transparent 60%), radial-gradient(ellipse at 80% 20%, rgba(30,58,138,0.1) 0%, transparent 50%), #0A0A0A; }
```

### Content Sections
- Asymmetric grids preferred: `1:2`, `2:1`, `1:1.6` — not equal columns
- Section padding: `120px` vertical desktop, `80px` mobile
- Cards: hover lift (`translateY(-4px)`) + inner image zoom
- Max 3 cards per row on desktop; single column mobile

### Navigation
- Fixed top, `height: 60–72px`
- Logo left, links right (max 5 items), single CTA button
- Backdrop blur activates after `50px` scroll
- Mobile: full-screen slide-over with staggered link reveals

### Footer
- Dark, full-width
- 3-column: logo + tagline | links | social/contact
- 1px top border only
- Small print: `12px` micro text

---

## 5. COMPONENT SPECIFICATIONS

### Buttons

```css
/* Primary CTA */
.btn-primary {
  background: var(--accent);
  color: #0A0A0A; /* 8.8:1 on champagne; white is only 2.25:1. On a navy accent use #fff */
  padding: 14px 28px;
  border-radius: 10px;
  font-size: 15px;
  font-weight: 600;
  letter-spacing: 0.01em;
  border: none;
  cursor: pointer;
  transition: transform 250ms var(--ease-out-material), box-shadow 250ms var(--ease-out-material);
}
.btn-primary:hover { transform: translateY(-2px); box-shadow: 0 8px 24px rgba(201,169,97,0.25); }
.btn-primary:active { transform: scale(0.97); }

/* Ghost/secondary */
.btn-ghost {
  background: transparent;
  color: var(--text-primary);
  padding: 13px 26px;
  border-radius: 10px;
  border: 1px solid var(--border);
  transition: background 250ms var(--ease-out-material), border-color 250ms;
}
.btn-ghost:hover { background: rgba(255,255,255,0.04); border-color: rgba(255,255,255,0.2); }
```

### Cards

```css
.card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 18px;
  overflow: hidden;
  transition: transform 300ms var(--ease-out-material), box-shadow 300ms var(--ease-out-material);
}
.card:hover { transform: translateY(-4px); box-shadow: 0 20px 60px rgba(0,0,0,0.3); }
.card-image { overflow: hidden; }
.card-image img { transition: transform 600ms var(--ease-out-smooth); }
.card:hover .card-image img { transform: scale(1.05); }
```

### Dividers
- Use `1px` borders, `rgba(255,255,255,0.08)` dark / `rgba(0,0,0,0.08)` light
- No thick rule lines; no decorative swooshes
- Whitespace IS the divider between most sections

---

## 6. ELEVATION MODEL

Lumina avoids heavy drop shadows. Use this hierarchy instead:

| Level | Method |
|---|---|
| Base content | Background color only |
| Raised cards | `border: 1px solid rgba(255,255,255,0.08)` + bg color shift |
| Floating elements | Backdrop blur + border + very subtle `box-shadow: 0 4px 24px rgba(0,0,0,0.2)` |
| Modal/overlay | Darker backdrop + stronger blur + `0 24px 80px rgba(0,0,0,0.5)` |

**Rule:** If you're tempted to add a shadow, first try a border + background shift.

---

## 7. ACCESSIBILITY & PERFORMANCE

- Always include `prefers-reduced-motion` override:
  ```css
  @media (prefers-reduced-motion: reduce) {
    *, *::before, *::after { animation-duration: 0.01ms !important; transition-duration: 0.01ms !important; }
  }
  ```
- All animations use `transform` and `opacity` only — GPU composited, no layout thrash
- `will-change: transform` sparingly (only on elements with complex animations)
- Images: lazy load offscreen; use `aspect-ratio` CSS to prevent layout shift
- Focus states: a visible `outline: 2px solid` in the accent with `outline-offset: 3px` on `:focus-visible` (box-shadow rings vanish in high-contrast mode); use `#7D6226` on light backgrounds
- Text contrast: minimum 4.5:1 ratio (AAA preferred for body)
- Font loading: use `font-display: swap`

---

## 8. CSS VARIABLES STARTER (copy-paste boilerplate)

```css
:root {
  /* Colors — Dark Mode Default */
  --bg: #0A0A0A;
  --surface: #141414;
  --border: #262626;
  --text-primary: #F5F5F5;
  --text-secondary: #A3A3A3;
  --accent: #C9A961;
  --accent-glow: rgba(201,169,97,0.2);

  /* Typography */
  --font-display: 'Inter var', 'Inter', 'Helvetica Neue', sans-serif;
  --font-body: 'Inter var', 'Inter', system-ui, sans-serif;

  /* Spacing */
  --space-xs: 8px; --space-sm: 16px; --space-md: 24px;
  --space-lg: 48px; --space-xl: 80px; --space-2xl: 120px;

  /* Easing */
  --ease-out-expo: cubic-bezier(0.16, 1, 0.3, 1);
  --ease-out-smooth: cubic-bezier(0.25, 0.46, 0.45, 0.94);
  --ease-out-material: cubic-bezier(0.4, 0, 0.2, 1);
  --ease-sharp: cubic-bezier(0.87, 0, 0.13, 1);

  /* Layout */
  --max-content: 1200px;
  --max-hero: 1400px;
  --max-reading: 900px;
  --radius-card: 18px;
  --radius-btn: 10px;
}
```

---

## 9. WHAT MAKES LUMINA DIFFERENT (ANTI-PATTERNS TO AVOID)

| ❌ Never | ✅ Instead |
|---|---|
| Purple gradient on white | Champagne/navy on deep black or warm white |
| Bounce/elastic animations | Smooth exponential ease-out |
| Multiple accent colors | Single accent, used sparingly |
| Centered body text | Left-aligned body; center only display headlines |
| Heavy drop shadows | Subtle borders + bg shifts |
| Busy micro-interactions everywhere | 2–3 signature moments done beautifully |
| Equal grid columns | Asymmetric 1:2 / 2:1 ratios |
| `ease-in-out` | Custom cubic-bezier from the table above |
| Decorative elements "just because" | Every element earns its place |
| Generic stock photo vibes | Real photography or no imagery — never clip art |

---

## 10. QUICK REFERENCE SUMMARY

**The Lumina checklist before shipping:**
- [ ] One accent color only
- [ ] CSS variables defined and used throughout
- [ ] Scroll reveal with IntersectionObserver + staggered delay
- [ ] Glass nav on scroll
- [ ] Hover states: card lift + image zoom
- [ ] Button: hover rise + press compress
- [ ] `prefers-reduced-motion` respected
- [ ] Typography: display huge, body generous line-height
- [ ] Whitespace: breathe between sections (120px desktop)
- [ ] No heavy shadows — borders and bg shifts for elevation

---

*Lumina: Invisible technology. Visible craft. Effortless flow.*