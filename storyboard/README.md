# Therapy Speak Gone Wrong · Instagram Portrait Storyboard

This board contains seven scenes and 16 standalone, editable **9:16 portrait animation frames at 1080 × 1920**, composed for Instagram Reels. The Word board uses A4 portrait pages and keeps exactly one complete scene per page; a scene's keyframes stay together on that page. `Script Video Kode Etik.pdf` is the authority for dialogue and narration. Scene 1 presenter dialogue and the Scene 3–4 voice-over remain verbatim; Scene 3 stays as three independent cases. SVG frames and PNG previews keep the same portrait canvas; the web and Word storyboard may arrange several frames as smaller previews.

## Cherry Cola Editorial design system

| Color | Hex | Use |
|---|---|---|
| Black Cherry | `#351E2A` | Identity, grounding backgrounds, primary text |
| Cherry Red | `#A83F55` | Incorrect labels, conflict, warnings |
| Butter Yellow | `#F2D98D` | Key insight and emphasis |
| Powder Blue | `#C7DCE8` | Calm backgrounds, social UI, visual correction cues |
| Warm Cream | `#F8F3EA` | Reading surfaces, cards, comments |
| Muted Sage | `#A8B5A0` | Understanding, reflection, corrections, solutions |

Typography uses Space Grotesk for headlines, DM Sans for dialogue and body copy, and IBM Plex Mono for small production labels. The bundled TTF files and individual SIL Open Font License notices are in `assets/`. Existing Storyset illustrations remain in place; the palette restyles authored backgrounds, cards, UI, text, and composition overlays.

## Short-video UI safe area

Important text stays inside **x=65–1015, y=269–1248** on the 1080 × 1920 canvas. The additional **y=1248–1536** band (15% of the frame) may contain secondary props and illustration, but no text or key message. The top 14% and bottom 20% remain background-only, as do the 6% side margins. The 20% bottom reserve is this storyboard's chosen layout; Meta's Reels video-ad guide recommends 35% and doesn't establish a universal organic-Reels measurement. TikTok safe zones vary with caption length and add-ons, while YouTube Shorts uses editor guides instead of a published fixed percentage. Read the [platform-source research note](../docs/research/short-video-portrait-safe-zones.md) before adapting exports to another placement.

The separate [Scene 2 motion study](motion.html) is a 35-second HyperFrames project built from the storyboard SVG layers and GSAP timelines. It animates the room, shelves, flowers, character and hand, comment scroll, hashtag cloud, and closing statements. The public page has HyperFrames playback and seek controls plus scene jumps; the project in `hyperframes/` keeps the root timeline and three editable scene compositions.

Its cuts now follow the Scene 2 voice-over: 02A · 00:30–00:45 carries the opening explanation and comments, 02B · 00:45–00:55 carries the benefit of learning psychology, and 02C · 00:55–01:05 carries “But here's the problem” and the closing statements. A gaslighting comment pops out and zooms on the left as that term is spoken.

## Revised scenes

### Scene 1 · The Hook · 00:00–00:30

One continuous Black Cherry composition isolates the woman’s `Character` object from Storyset’s *People Creating Robot · Rafiki* illustration. She is centered in a half-body crop; the robot, panels, background, pointer, and presenter frame are removed. The small tablet integrated with her hand pose stays. Four Warm Cream comment cards appear in sequence with Butter Yellow, Powder Blue, and Cherry Red accents; they use pseudonyms (Naya, Bagas, Rani, and Dito), generic avatars, and no platform marks.

The presenter source is [People Creating Robot · Storyset / Rafiki](https://storyset.com/illustration/people-creating-robot/rafiki), free with attribution. The 40% adaptation limit is audited per source object. Within the 41-drawable `Character` object, six lower-body paths are cropped and six outfit paths recolored (12/41 changed or cropped; 29/41, or 70.7%, remain intact). The tablet stays because it is integrated with her hand pose. Other illustration objects are excluded. Three short safe excerpts come from public Reddit comments. The narcissistic example is marked `TIRUAN (bukan komentar asli)` in the source audit because a safe matching public excerpt was not found. Every source lists its platform, URL, and access date in the Word and web boards. The names shown on the comment cards are pseudonyms, not the original account names.

### Scene 2B · Hashtag cloud

Fifty-six independently editable Caveat hashtags overlap and rotate across a Black Cherry frame. The six script terms are joined by fifty related terms. Three hero terms dominate the center; tags range from small supporting text to type eight times larger. The individual SVG groups appear in accelerating intervals and accumulate into the full-screen cloud. The bundled [Caveat font](https://github.com/google/fonts/tree/main/ofl/caveat) uses SIL Open Font License 1.1; its license is included with the editable source bundle.

### Scene 3 · When Normal Emotions Become Labels · 01:05–01:55

Three independent cases follow the source script. Each has a Powder Blue field, one existing source illustration, a Cherry Red mistaken-label group, and a separate Muted Sage correction group for the animator to reveal at “Padahal...”. Warm Cream cards and Butter Yellow emphasis support the editorial hierarchy. There is no shared story between cases.

| Frame | Time | Visual |
|---|---|---|
| 03A | 01:05–01:20 | Message read without reply · `They're avoidant!` |
| 03B | 01:20–01:35 | Person cries after missing a target · `I'm depressed!` |
| 03C | 01:35–01:50 | Two people disagree · `You're gaslighting me!` |
| 03D | 01:50–01:55 | Centered text: `One behavior ≠ A psychological diagnosis.` |

Each case uses Powder Blue `#C7DCE8` behind the illustration. Corrections use Muted Sage with Black Cherry text; incorrect labels use Cherry Red with Warm Cream text. Source credits and links remain in the storyboard. Case 03B reuses the same Co-workers Raka as 4A, 4B, 4B2, and 4C; the target marker remains a separate composition layer.

### Scene 4 · Why Does It Matter? · 01:55–02:35

Five consecutive beats show one cause-and-effect story. Raka misreads his own sadness; he misjudges Dina during a work disagreement; he applies an unsupported `NARSISTIK` label; the label spreads through the group; Dina ends alone. Warm Cream grounds each frame; Powder Blue and Muted Sage distinguish Raka and Dina; Cherry Red tracks the label and conflict, while Butter Yellow highlights emotion and context. The visual does not claim that Dina is narcissistic. The original narration is unchanged.

| Frame | Time | Duration | Visual / VO cue |
|---|---|---:|---|
| 4A | 01:55–02:07 | 12 sec | Raka alone in the shared office illustration; self-label overlay · V0 + V1 |
| 4B | 02:07–02:12 | 5 sec | Meeting conflict and two replies · V2 |
| 4B2 | 02:12–02:17 | 5 sec | Raka labels Dina · V3 |
| 4C | 02:17–02:27 | 10 sec | Raka posts about Dina and the warning spreads · V4 |
| 4D | 02:27–02:35 | 8 sec | Dina alone with closing text · V5 |

Frame 4A uses the Co-workers · Rafiki office base with Dina's character removed. Frames 4B and 4B2 show Raka and Dina together; 4C shows Raka alone composing the warning post and group notifications; 4D keeps Dina alone with the requested on-screen text: `Don't reduce people to labels.` The small handheld object in Raka's hand is omitted from every Scene 4 frame. Beat-specific target, thought, label, post, and notification graphics remain editable overlays. Dialogue in 4B has no connector arrows. No domino tiles appear in any Scene 4 frame.

Scene 4A reuses the Co-workers · Rafiki base with Dina omitted. Frames 4B–4C reuse the complete illustration with both characters. Scene 4D is a separate Dina-only composition; 57/158 drawable source elements change or are omitted (36.1%), leaving 101/158 unchanged.

## Existing scenes kept in place

| Scene | Time | Frames |
|---|---|---|
| 2 · What Is Therapy Speak? | 00:30–01:05 | 02A–02C, plus six separate scroll comments in `scene-02-komponen.svg` |
| 5 · The Ethical Side of Psychology | 02:35–03:20 | 05 |
| 6 · How to Use Therapy Speak Wisely | 03:20–03:50 | 06 |
| 7 · Closing | 03:50–04:00 | 07 |

Scene 5 uses a Black Cherry background with Warm Cream article cards and Cherry Red article numbers. Scene 6 uses a Butter Yellow background with Warm Cream checklist cards and Muted Sage checks. Scene 7 uses Black Cherry with Powder Blue `THINK`, Butter Yellow `LABEL`, and a Muted Sage closing card with: “Psychology should help us understand people, not reduce them to labels.”

## Assets, attribution, and visual audit

- [People Creating Robot · Storyset / Rafiki](https://storyset.com/illustration/people-creating-robot/rafiki) supplies the Scene 1 presenter. It is free with attribution. The woman’s 41-element `Character` object has 12 elements changed or cropped (29.3%); 29 remain intact. Other source objects are not included in the scene.
- [Co-workers · Storyset / Rafiki](https://storyset.com/illustration/co-workers/rafiki) supplies the office illustration for 4A–4C; Dina's character object is omitted in 4A and 4C, and both characters appear in 4B–4B2. It also supplies Dina's 4D composition. In 4D, 57/158 drawable source elements change or are omitted (36.1%), leaving 101/158 unchanged.
- [Co-workers · Storyset / Rafiki](https://storyset.com/illustration/co-workers/rafiki) supplies the Raka character used in 03B; the missed-target marker and correction are separate overlays.
- Scene 3 illustration sources are credited in the scene artwork and on the web and Word boards. Storyset assets are free with attribution; review the [Storyset terms](https://storyset.com/terms) for publishing.
- Scene 1 comment excerpts and their public URLs, platform, and access date appear in the web and Word source audit. Cards show pseudonyms rather than source account names; profile photos and platform brands do not appear. The fourth comment is explicitly marked as a synthetic example in the audit.
- Space Grotesk, DM Sans, and IBM Plex Mono fonts are included with their SIL Open Font License notices in `assets/`; Caveat remains the handwritten typeface for Scene 2B.
- Each standalone scene frame contains only the animation composition, source illustration, props, overlays, and on-screen text. Board titles, timecodes, footers, legends, credits, and production notes stay outside scene artwork.
- The updated 03B and Scene 4 SVG/PNG frames were rendered and visually inspected for character continuity and composition.

Open the [live editable web storyboard](https://nkurnia1031.github.io/video_hani/storyboard/), download the [Word storyboard](Storyboard_Therapy_Speak_Gone_Wrong.docx), or inspect the [portrait visual-audit contact sheet](previews/contact-sheet.png). All scene SVGs and text groups are editable; no generated character art was used.
