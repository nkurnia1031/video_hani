# Motion review · Scene 2–3 · 2026-11-30

## Scene 2: HyperFrames and Rive

- The source VO is 44.064 seconds. Long breath and silence gaps were cut while short clause pauses were kept, producing a 34.992-second edit. The cut map is in `assets/voice/scene2-vo-cut-map.json`.
- Scene 2 is 35 seconds: 02A 15.520 s, 02B 11.833 s, and 02C 7.647 s. The 30 fps renders use the same story beats and final mixed audio. Captions use the existing script text; no ASR transcript was available, so they are not claimed as a word-accurate transcription of this recording.
- The rendered HyperFrames MP4 is 1080×1920; the Rive MP4 is 720×1280. Both are H.264, AAC stereo at 48 kHz, 30 fps, and 35 seconds. Their extracted AAC streams have the same SHA-256: `6f43a32829addde9e7415d91f3c0e0892a2024e9ce217094a8d7705cf9331443`.
- 02A uses a close opening followed by a pull-back, phone-to-feed transition, comment card, and feed scroll. The Rive scroll keyframes were corrected to begin at the same 3.8-second beat as HyperFrames. Final samples at 4 and 10 seconds show matching feed positions.
- 02B differs by tool: HyperFrames staggers the hashtag cloud build; Rive fades in its composed cloud and emphasizes the central terms. 02C uses the same closing text and audio beat; the transition treatment differs (HyperFrames iris, Rive color fade).
- The Rive artboards remain editable RML vector files in `rive/scene-02a` through `rive/scene-02c`. `rive/render_scene2.py` captures the Rive window under Xvfb because the CLI's fast screenshot path omitted the dense 02B cloud in this software-rendered environment.
- `scene-02-comparison.html` provides synchronized native video players, shared-audio and timing facts, production differences, and links to both project sources. Storyset art credit is retained on the page.

## Verification

- HyperFrames check artifact `84dbeb70-cef6-4d8e-b148-48c4aed7c766.json`: overall `ok: true`, zero errors; runtime and audio checks have no warnings; contrast passed 154/154. Lint has two composition-size warnings. Layout has 80 warnings, mainly the intentional full-frame room artwork, social safe-zone placement, and layered word-cloud overlaps.
- Rive CLI verification reported zero errors and warnings for the three artboards. The updated 02A scroll timing was verified before the final capture.
- Final MP4 contact samples at 4, 10, 15.5, 21.5, 27.5, and 32 seconds were visually reviewed. The scene transition, 02B cloud, and final 02C cards are present in both exports.
- Comparison-page copy lint: zero FAIL and zero WARN. The design finish gate returned `GATE: ERROR`: neither consistency nor layout checker could find Chrome/Chromium in this environment. Per the gate instructions, it was not rerun. The page could not receive its automated browser layout check here.
- Audio streams and metadata were compared; a playback/listening check was not available in this environment. The matching audio stream means both versions carry exactly the same VO, music, and six SFX cues.

## Scene 3 notes

- Scene 3 remains three independent cases and its original 50-second duration. Its simulated captions use the exact PDF VO, animate word by word, and sit below the sage correction card, clear of the characters and social UI edges. The voice recording is not embedded.
- “Cylinder Five” by Chris Zabriskie is the subdued reflective music bed under the future VO. Comment, transition, storm, and closing cues keep distinct roles and levels as listed in `AUDIO_CREDITS.md`.
