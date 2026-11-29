# Motion review · Scene 2–3 · 2026-11-29

## Design and timing

- Both player sequences use a 1080×1920 portrait frame, Cherry Cola Editorial colors, and local Space Grotesk, DM Sans, and IBM Plex Mono fonts. The player keeps each scene at 9:16 on narrow and wide viewports.
- Scene 02A stays a single room composition. Social comments scroll through the feed, then the selected gaslighting comment enlarges on the left so it does not cover the character. Comment spacing is compact and the phone movement stays limited to a small, natural angle change; the head does not move independently.
- Scene 02B builds 50 supporting hashtags and the six script terms through staggered scale and rotation tweens. The full portrait fills with a deliberately chaotic word cloud. The six hero words use Warm Cream lettering with Cherry Red outlines to preserve legibility on Black Cherry. A recorded storm excerpt accompanies the build.
- Scene 02C retains both closing statements and gives each the same soft landing cue. No separate scroll sound is used.
- Scene 3 remains three independent cases and its original 50-second duration. Its simulated captions use the exact PDF VO, animate word by word, and sit below the sage correction card, clear of the characters and social UI edges. The voice recording is not embedded.
- “Cylinder Five” by Chris Zabriskie is the subdued reflective music bed under the future VO. Comment, transition, storm, and closing cues keep distinct roles and levels as listed in [`AUDIO_CREDITS.md`](AUDIO_CREDITS.md).

## Verification

- HyperFrames 0.9.106 snapshots were rendered and visually inspected for Scene 2 comment emphasis and final cloud build, and for Scene 3 cases 03A–03C, word captions, correction cards, and end card.
- Scene 2 browser check sampled 5.4, 18.5, 23.5, and 27 seconds: no runtime errors, contrast, motion, or audio findings. Two composition-size lint warnings remain. Ten safe-zone warnings mark the mock phone header and comments inside the deliberately edge-to-edge phone feed.
- Scene 3 browser check sampled 8, 23, 38, and 47 seconds: zero lint, runtime, layout, contrast, and audio errors or warnings after the caption and read-receipt adjustments. The voice-over caption text remains unchanged.
- Audio analysis reports no missing media or clipping. The mix and cue levels were measured, not listened to. No final video render was produced.
- The latest checks used representative timestamps and skipped the craft pass; earlier full craft analysis reported only small-text warnings on supporting UI labels. The word-by-word caption copy and the final cards were visually inspected in the latest snapshots.

## Review notes

Scene 2’s screen-filling cloud intentionally overlaps supporting tags. The hero terms remain legible, while the smaller tags work as fast editorial texture rather than sustained reading copy. Scene 3’s caption pacing is an editable VO timing simulation and should be retimed to a recorded performance before export.
