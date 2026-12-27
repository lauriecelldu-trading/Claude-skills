---
name: "design-system-extractor"
description: "Use when turning a website, brand document or screenshots into a reusable design system: colours, type, spacing, components and rules that Claude or a builder tool can follow."
---

# Design system extractor

Study a brand that the person owns, works for or has permission to use. Write down its rules so every new page matches.

## 1. Gather evidence

Collect at least two kinds of source, because a website and the real documents often disagree:

- Live website: read the CSS for exact colours, fonts, radius and spacing
- Real documents: reports, decks, forms, signage photos
- Brand guidelines, if they exist. These win over everything else.

When sources disagree, show both and ask which one is in use now. If nobody can answer, trust the newest document made by the company's own team.

Mark each value **measured** (read from code or a guideline) or **estimated** (picked from an image). Never present an estimate as exact.

## 2. Write the system

| Part | Record |
|---|---|
| Character | Three adjectives, and what the brand never looks like |
| Colour | Name, hex, job, light and dark versions, contrast ratio of each text pair |
| Type | Families, weights, scale, line height, a free fallback if the font is licensed |
| Space | Base unit, section spacing, page width |
| Shape | Radius, borders, shadows |
| Components | Button, input, card, table, navigation, each with hover, focus, disabled and error |
| Motion | Durations, easing, what moves and what never does |
| Voice | Three do and don't examples |

Give every colour a job. "Orange: primary action only" is useful. "Orange" is not.

## 3. Name the signature

Find the one or two details that make it recognisable, such as square corners, a diagonal panel or a tinted table row. Put them near the top. These are what generic copies miss.

## 4. Deliver

1. `DESIGN.md` with the tables above
2. CSS variables, ready to paste
3. One sample page using every component
4. An anti-patterns list: five things that would break the look

## Check

- Body text contrast is 4.5:1 or better. If a brand colour fails, keep it for decoration and give a darker or lighter version for text.
- The sample page works at phone width.
- Logos, photos and paid fonts are not copied into the system without permission. Link to the official source.
- Client systems stay private unless the client agrees to share them.
