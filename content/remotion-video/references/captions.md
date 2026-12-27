# Remotion Captions Reference

## Install
```bash
npm install @remotion/captions
```

## Full Pipeline

### 1. Transcribe (Whisper via Lambda or local)
```tsx
import { transcribe } from "@remotion/captions";

const { captions } = await transcribe({
  input: "https://example.com/audio.mp3",
  model: "base.en",
});
```

### 2. Use captions in a composition
```tsx
import { useCurrentFrame, useVideoConfig } from "remotion";
import { getSubtitlesForFrame } from "@remotion/captions";

export const SubtitleOverlay: React.FC<{ captions: Caption[] }> = ({ captions }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const activeCaption = getSubtitlesForFrame({ captions, frame, fps });

  return (
    <AbsoluteFill style={{ justifyContent: "flex-end", alignItems: "center", paddingBottom: 80 }}>
      {activeCaption && (
        <div style={{
          color: "white",
          fontSize: 48,
          fontWeight: 700,
          textAlign: "center",
          textShadow: "0 2px 8px rgba(0,0,0,0.8)",
          maxWidth: "80%",
        }}>
          {activeCaption.text}
        </div>
      )}
    </AbsoluteFill>
  );
};
```

### 3. Word-level highlight captions
```tsx
// Map word timestamps → highlight current word
{words.map((word, i) => {
  const isActive = frame >= word.startFrame && frame < word.endFrame;
  return (
    <span key={i} style={{ color: isActive ? "#FFD700" : "white" }}>
      {word.text}{" "}
    </span>
  );
})}
```

## Animated Captions Package
Remotion also ships `@remotion/animated-captions` with pre-built subtitle animations:
https://www.remotion.dev/docs/animated-captions
