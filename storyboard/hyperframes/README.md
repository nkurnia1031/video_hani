# HyperFrames animation sources

These 9:16 compositions use 1080×1920 frames and the Cherry Cola Editorial palette. The web players are collected on `../motion.html`.

## Projects

- The root project is Scene 2 (35 seconds). `compositions/scene-02a.html` animates the existing room illustration, props, seated person, phone, and ten comments. The person and chair are composed in the lower-right from the opening; the opening camera centers the full seated figure, then pulls out to reveal the room. The person and handheld phone scale together to 120%, while the central feed phone is about 32% larger than its original scale. A 555 px gaslighting comment card appears below-left of the feed phone without covering the seated person.
- `scene-03/` is the 50-second Scene 3 timeline with three separate 15-second cases and a 5-second closing frame.
- `scene-04/` is the 40-second Scene 4 timeline, linking five Raka and Dina beats with motivated camera pushes and shape/action match cuts.
- `scene-05/` is the 45-second Scene 5 timeline. A closed book cover opens into the four code-of-ethics principles, revealed in VO order.
- `scene-06/` is the 30-second Scene 6 timeline. Each of the three checklist actions has its own full-frame illustration and voice-over segment.
- `scene-07/` is the 10-second Scene 7 timeline. The Scene 2 hashtag cloud dissolves into people before the closing headline lands.

## Captions and audio

Every animated scene composition carries a word-by-word caption overlay copied verbatim from `Script Video Kode Etik.pdf`. Its timing is a first-pass simulation distributed across each VO segment; there is no recorded voice-over in these projects. The motion page labels this clearly so captions can be retimed when the final VO recording exists.

All scene artwork reuses the storyboard's credited Storyset SVGs. Character art is not generated. Fonts are Space Grotesk, DM Sans, and IBM Plex Mono; their OFL licenses are in each project's `assets/fonts/` folder. Music and sound-effect licenses and links are listed in `AUDIO_CREDITS.md` and the nested scene READMEs.

## Editing and validation

Edit the SVG layer markup and seekable GSAP timelines inside each composition template. Each independent scene project has its own pinned HyperFrames CLI check script; `.github/workflows/hyperframes-check.yml` runs the browser checks for Scenes 2–7 in GitHub Actions.

The static player loads GSAP and `@hyperframes/player` from jsDelivr. Local fonts, music, SFX, and Storyset scene SVGs are included in their project folders.
