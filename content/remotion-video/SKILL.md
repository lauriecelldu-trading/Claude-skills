---
name: "remotion-video"
description: "Use when making videos with code in Remotion (React and TypeScript): scaffolding a project, animation, captions, audio, transitions, parameterised videos and rendering MP4s."
---

# Remotion Video Skill

Remotion lets you build real MP4 videos using React components. Every frame = a React render. You control time via `useCurrentFrame()`.

---

## 1. Quick Start

```bash
npx create-video@latest
# Choose a template, then:
npm run dev        # opens Remotion Studio (live preview)
npm run build      # renders to MP4
```

**Requirements:** Node ≥ 16 or Bun ≥ 1.0.3. macOS 13+ or Linux (glibc ≥ 2.35).

---

## 2. Core Mental Model

```
Video = React component(frame) → image
        repeated N times at fps
```

Key hooks:
| Hook | Returns | Use for |
|---|---|---|
| `useCurrentFrame()` | `number` (0-based) | drive all animation |
| `useVideoConfig()` | `{fps, width, height, durationInFrames}` | responsive sizing |

---

## 3. Composition (the root)

```tsx
// src/Root.tsx
import { Composition } from "remotion";
import { MyScene } from "./MyScene";

export const RemotionRoot = () => (
  <Composition
    id="MyScene"
    component={MyScene}
    durationInFrames={150}   // 5s at 30fps
    fps={30}
    width={1920}
    height={1080}
  />
);
```

Register multiple with `<><Composition/><Composition/></>`.

---

## 4. Animation Primitives

### interpolate()
```tsx
import { interpolate, useCurrentFrame } from "remotion";
const frame = useCurrentFrame();

const opacity = interpolate(frame, [0, 30], [0, 1], {
  extrapolateRight: "clamp",
});
```

### spring()
```tsx
import { spring, useCurrentFrame, useVideoConfig } from "remotion";
const { fps } = useVideoConfig();

const scale = spring({ frame, fps });  // smooth 0→1
// Customize: spring({ frame, fps, config: { damping: 200 } })
```

### Sequence & Series
```tsx
import { Sequence, Series } from "remotion";

// Offset a clip by N frames
<Sequence from={30} durationInFrames={60}>
  <MyClip />
</Sequence>

// Clips play back-to-back
<Series>
  <Series.Sequence durationInFrames={60}><TitleCard /></Series.Sequence>
  <Series.Sequence durationInFrames={90}><MainContent /></Series.Sequence>
</Series>
```

---

## 5. Layout Utility

```tsx
import { AbsoluteFill } from "remotion";

// Full-canvas layer (position: absolute, inset: 0)
<AbsoluteFill style={{ backgroundColor: "#000" }}>
  <YourContent />
</AbsoluteFill>
```

---

## 6. Media: Video, Audio, Image

```tsx
import { OffthreadVideo, Audio, Img } from "remotion";
import { staticFile } from "remotion";

<OffthreadVideo src={staticFile("clip.mp4")} />
<Audio src={staticFile("music.mp3")} volume={0.5} />
<Img src={staticFile("logo.png")} />
```

Put assets in `public/` → reference with `staticFile("filename")`.

---

## 7. Captions

```tsx
import { loadFont } from "@remotion/google-fonts/Inter";
// npm install @remotion/captions  first

// Remotion has a full captions pipeline:
// transcribe → align → render as <Subtitle> component
```

See `references/captions.md` for full caption workflow.

---

## 8. Parameterized Videos

Pass data via `defaultProps` + `inputProps`:

```tsx
// Composition
<Composition
  id="SalesVideo"
  component={SalesVideo}
  defaultProps={{ name: "World", accentColor: "#ff0050" }}
  ...
/>

// Component
const SalesVideo: React.FC<{ name: string; accentColor: string }> = ({ name, accentColor }) => { ... }

// Render with override
npx remotion render SalesVideo --props='{"name":"Sam"}'
```

---

## 9. Rendering Options

| Method | Command / API | Best for |
|---|---|---|
| Local CLI | `npx remotion render` | Dev & personal use |
| Server-side | `renderMedia()` from `@remotion/renderer` | Node.js backends |
| Lambda | `@remotion/lambda` | Scalable cloud rendering |
| Client-side | `@remotion/player` embed | In-browser preview/export |

### Local render
```bash
npx remotion render src/index.ts MyScene out/video.mp4
# Or: npm run build
```

---

## 10. Remotion Player (embed in app)

```tsx
import { Player } from "@remotion/player";
import { MyComposition } from "./MyComposition";

<Player
  component={MyComposition}
  durationInFrames={150}
  fps={30}
  compositionWidth={1920}
  compositionHeight={1080}
  controls
/>
```

---

## 11. Project File Structure

```
my-video/
├── public/          ← static assets (video, audio, images)
├── src/
│   ├── Root.tsx     ← register compositions here
│   ├── index.ts     ← entry point
│   └── MyScene.tsx  ← your components
├── remotion.config.ts
└── package.json
```

---

## 12. Common Patterns

### Fade in text
```tsx
const frame = useCurrentFrame();
const opacity = interpolate(frame, [0, 20], [0, 1], { extrapolateRight: "clamp" });
<div style={{ opacity }}>Hello</div>
```

### Slide up
```tsx
const y = interpolate(frame, [0, 30], [50, 0], { extrapolateRight: "clamp" });
<div style={{ transform: `translateY(${y}px)` }}>Slide</div>
```

### Stagger children
```tsx
{items.map((item, i) => (
  <Sequence key={i} from={i * 10}>
    <Item data={item} />
  </Sequence>
))}
```

### Loop animation
```tsx
const LOOP = 60;
const progress = (frame % LOOP) / LOOP;  // 0→1 repeating
```

---

## 13. Gentle Monster-Style Cinematic Video

To achieve an editorial, luxury-cinematic aesthetic (full-bleed visuals, slow reveals, minimal type, dramatic timing):

```tsx
// Dark canvas, full bleed
<AbsoluteFill style={{ background: "#080808" }}>
  <OffthreadVideo src={staticFile("hero.mp4")} style={{ width: "100%", height: "100%", objectFit: "cover" }} />

  {/* Overlay vignette */}
  <AbsoluteFill style={{
    background: "radial-gradient(ellipse at center, transparent 40%, rgba(0,0,0,0.8) 100%)"
  }} />

  {/* Slow reveal title */}
  <AbsoluteFill style={{ justifyContent: "flex-end", padding: 80 }}>
    <TitleCard />
  </AbsoluteFill>
</AbsoluteFill>
```

For title typography — track up letter-spacing over frames, fade in from 0 opacity, use a luxury serif or geometric sans. Keep durationInFrames generous (180–300 frames at 30fps = 6–10s per scene).

---

## 14. Templates

Run `npx create-video@latest` and choose:
- **Blank** — empty canvas
- **Hello World** — recommended for learning
- **Next.js** — embed Player in Next app
- **React Router** — SPA with video

Browse all: https://www.remotion.dev/templates

---

## 15. Key Links

- Docs: https://www.remotion.dev/docs
- API Reference: https://www.remotion.dev/docs/api
- Templates: https://www.remotion.dev/templates
- Prompts (AI): https://remotion.dev/prompts
- Discord: https://remotion.dev/discord
- Lambda docs: https://www.remotion.dev/docs/lambda
- Player docs: https://www.remotion.dev/docs/player

---

## Reference Files

- `references/captions.md` — Full captions/subtitle pipeline
- `references/lambda.md` — Lambda serverless rendering setup
- `references/patterns.md` — Advanced animation patterns (scroll, scroll-linked, 3D, lottie)
