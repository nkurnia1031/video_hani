# AniCraft rig prototype for scene 06B

This isolated prototype checks whether AniCraft's shape rig can produce a smooth explanatory arm gesture from the existing Storyset character. It does not replace the production 06B composition.

## Result

The standing speaker from the Storyset `Co-workers` illustration is imported as SVG into AniCraft 0.3.0. A two-bone rig drives the left arm through one conversational gesture, then returns it to rest. The original body, head, legs, and second arm remain in place, so the feet stay planted. The broad ground ellipse from the source was omitted because it expanded beyond the cropped character viewport; a small CSS ground shadow anchors the feet in the preview.

The AniCraft document is `project/anicraft-speaker.anicraft`. AniCraft 0.3.0 was built locally from the upstream source tag and installed for this session at `/tmp/anicraft-install/bin/anicraft-cli` (version verified). The CLI's Lottie exporter wrote a 30 fps, 54-frame (1.8 second) animation at `preview/assets/anicraft-speaker.json`. Its exporter reports that Sine easing is sampled frame by frame because Lottie does not preserve AniCraft's ease curves directly. This keeps the exported motion continuous at 30 fps, rather than switching between a few pose images.

The HyperFrames preview lasts 3 seconds and holds the settled pose after the 1.8 second gesture. The character is rendered in a separate child composition so the Lottie player remains seekable in Chromium. The public, responsive player is `demo.html`; it autoplays the gesture and includes play/pause controls.

## Source credit

Character artwork: [Storyset, Co-workers (Rafiki)](https://storyset.com/illustration/co-workers/rafiki). The prototype reuses the standing character from the downloaded SVG and retains its recognizable shape and colors. No character images were generated.

## Run the preview

Open [`demo.html`](demo.html) for the standalone animated viewer. The HyperFrames project remains in `preview/` for editing and Studio review.

From `preview/`, with HyperFrames CLI 0.10.1 installed and Chromium dependencies available:

```bash
npx hyperframes preview --background
npx hyperframes preview --status
```

The HyperFrames project was checked in Chromium at 0.0, 0.3, 0.6, 0.8, 1.1, 1.3, 1.6, and 2.2 seconds. Lint, runtime, and layout checks passed with no warnings; snapshots were visually reviewed. One informational finding notes that this silent prototype has no audio.

## Scope

This is a shape-rig proof of concept, not Adobe Animate Asset Warp parity. It exercises one character and one arm gesture only; it does not animate the listeners or change the production scene. Keep the work on branch `prototype/anicraft-character-rig` until the prototype is reviewed.
