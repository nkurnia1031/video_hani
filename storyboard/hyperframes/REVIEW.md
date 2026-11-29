# Motion review · Scene 2–3 · 2026-11-29

## Design and timing

- Both player sequences use a 1080×1920 portrait frame, Cherry Cola Editorial colors, and local Space Grotesk, DM Sans, and IBM Plex Mono fonts. The player keeps each scene at 9:16 on narrow and wide viewports.
- Scene 02A stays a single room composition. The man and chair are composed in the lower-right from the beginning, about 5% above the bottom; the opening camera centers the full seated figure, then pulls back to reveal the room without shifting the group. The handset grows into a centered feed that is 20% larger than the previous version. A 555 px gaslighting-comment card pops out below the phone on the left, with a visible gap from the phone and character. A small linked forearm-and-phone tween adds restrained playing motion; the head remains still. The static storyboard frame shows this settled pullback composition with the pop-out card. I inspected captures at 0.2s, 2.05s, 3.3s, 5.6s, and 9.6s after moving the seated group; the opening keeps the full figure visible, the handset transition follows the moved hand, and the final lower-right framing retains a small bottom margin.
- Both motion players have an accessible fullscreen toggle. The portrait frame stays 9:16 and is centered against the available viewport; the same button exits fullscreen.
- Scene 02B builds 50 supporting hashtags and the six script terms through staggered scale and rotation tweens. The full portrait fills with a deliberately chaotic word cloud. The six hero words use Warm Cream lettering with Cherry Red outlines to preserve legibility on Black Cherry. A recorded storm excerpt accompanies the build.
- Scene 02C retains both closing statements and gives each the same soft landing cue. The second statement enters 0.35 seconds later, with its cue aligned to its visible landing. No separate scroll sound is used.
- Scene 3 remains three independent cases and its original 50-second duration. Its simulated captions use the exact PDF VO, animate word by word, and sit below the sage correction card, clear of the characters and social UI edges. The voice recording is not embedded.
- “Cylinder Five” by Chris Zabriskie is the subdued reflective music bed under the future VO. Comment, transition, storm, and closing cues keep distinct roles and levels as listed in [`AUDIO_CREDITS.md`](AUDIO_CREDITS.md).

## Verification

- HyperFrames 0.9.106 snapshots were rendered and visually inspected for Scene 2 comment emphasis and final cloud build, and for Scene 3 cases 03A–03C, word captions, correction cards, and end card.
- Latest Scene 2 check sampled the revised opening, linked forearm motion, camera pullback, phone transition, and second closing statement at 0.2, 0.5, 0.9, 1.4, 2.2, 2.55, 2.9, 3.3, 3.8, 29.45, 29.8, and 30.15 seconds. Runtime, contrast, and audio checks have no errors or warnings. Two composition-size lint warnings remain. Layout reports 24 warnings, mainly room-art overflow and safe-zone notices for the scrolling phone feed; the checker also reports the known single text overlap during comment scrolling at 8.6 seconds. The capture at 29.45 seconds shows only the first closing card; the second card is visible at 29.8 seconds, when its audio cue is scheduled.
- Fullscreen was exercised in headless Chrome: clicking the Scene 2 control entered fullscreen, kept the player at 9:16 (338×600 in an 800×600 viewport), and clicking again exited fullscreen.
- Scene 3 browser check sampled 8, 23, 38, and 47 seconds: zero lint, runtime, layout, contrast, and audio errors or warnings after the caption and read-receipt adjustments. The voice-over caption text remains unchanged.
- Audio analysis reports no missing media or clipping. The mix and cue levels were measured, not listened to. No final video render was produced.
- The latest checks used representative timestamps and skipped the craft pass; earlier full craft analysis reported only small-text warnings on supporting UI labels. The word-by-word caption copy and the final cards were visually inspected in the latest snapshots.

## Review notes

Scene 2’s screen-filling cloud intentionally overlaps supporting tags. The hero terms remain legible, while the smaller tags work as fast editorial texture rather than sustained reading copy. Scene 3’s caption pacing is an editable VO timing simulation and should be retimed to a recorded performance before export.
