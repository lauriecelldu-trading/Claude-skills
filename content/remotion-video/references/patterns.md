# Advanced Remotion Patterns

## Scroll-linked animation
```tsx
// Tie animation to a scroll value passed as prop
const progress = interpolate(scrollY, [0, 1000], [0, 1], { extrapolateRight: "clamp" });
```

## 3D transforms
```tsx
<div style={{
  transform: `perspective(800px) rotateY(${interpolate(frame, [0, 60], [30, 0])}deg)`,
  transformOrigin: "center",
}}>
```

## Lottie animations
```bash
npm install @remotion/lottie
```
```tsx
import { Lottie } from "@remotion/lottie";
import animationData from "./my-animation.json";
<Lottie animationData={animationData} />
```

## Noise / organic motion
```tsx
// Use simplex-noise for organic movement
import { createNoise2D } from "simplex-noise";
const noise = createNoise2D();
const x = noise(frame * 0.02, 0) * 20;  // subtle drift
```

## Transitions between scenes
```tsx
import { TransitionSeries, fade, wipe } from "@remotion/transitions";

<TransitionSeries>
  <TransitionSeries.Sequence durationInFrames={60}>
    <Scene1 />
  </TransitionSeries.Sequence>
  <TransitionSeries.Transition presentation={fade()} timing={springTiming({ durationInFrames: 30 })} />
  <TransitionSeries.Sequence durationInFrames={90}>
    <Scene2 />
  </TransitionSeries.Sequence>
</TransitionSeries>
```
Install: `npm install @remotion/transitions`

## SVG path drawing animation
```tsx
const pathLength = 500;  // measure with path.getTotalLength()
const drawn = interpolate(frame, [0, 90], [pathLength, 0], { extrapolateRight: "clamp" });
<path strokeDasharray={pathLength} strokeDashoffset={drawn} />
```

## Text character stagger
```tsx
const text = "GENTLE MONSTER";
{text.split("").map((char, i) => {
  const delay = i * 3;
  const opacity = interpolate(frame, [delay, delay + 15], [0, 1], { extrapolateRight: "clamp" });
  return <span key={i} style={{ opacity }}>{char}</span>;
})}
```

## Cinematic letter-spacing reveal (luxury brand style)
```tsx
const letterSpacing = interpolate(frame, [0, 60], [20, 2], { extrapolateRight: "clamp" });
const opacity = interpolate(frame, [0, 40], [0, 1], { extrapolateRight: "clamp" });

<div style={{
  letterSpacing: `${letterSpacing}px`,
  opacity,
  fontFamily: "Helvetica Neue, sans-serif",
  fontWeight: 200,
  textTransform: "uppercase",
  fontSize: 72,
  color: "white",
}}>
  NEW COLLECTION
</div>
```

## Video Ken Burns effect
```tsx
const scale = interpolate(frame, [0, durationInFrames], [1, 1.15]);
const x = interpolate(frame, [0, durationInFrames], [0, -30]);

<OffthreadVideo
  src={staticFile("scene.mp4")}
  style={{
    transform: `scale(${scale}) translateX(${x}px)`,
    width: "100%",
    height: "100%",
    objectFit: "cover",
  }}
/>
```
