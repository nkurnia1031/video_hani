# Therapy Speak Gone Wrong · Instagram Portrait Storyboard

This board contains seven scenes and 16 standalone, editable **9:16 portrait animation frames at 1080 × 1920**, composed for Instagram Reels. The Word board uses A4 portrait pages and keeps exactly one complete scene per page; a scene's keyframes stay together on that page. `Script Video Kode Etik.pdf` is the authority for dialogue and narration. Scene 1 presenter dialogue and the Scene 3–4 voice-over remain verbatim; Scene 3 stays as three independent cases. SVG frames and PNG previews keep the same portrait canvas; the web and Word storyboard may arrange several frames as smaller previews.

## Cherry Cola Editorial design system

This Cherry Cola system replaces the older `Opsi_B_Color_Palette_Per_Scene.pdf` direction for the current storyboard. It changes the palette, typography, and styling while keeping the script and 9:16 portrait format as the production authority.

Download the current [Cherry Cola Editorial style guide (PDF)](Cherry_Cola_Editorial_Style_Guide.pdf) or its [editable Word source](Cherry_Cola_Editorial_Style_Guide.docx). The previous Opsi B PDF remains in the repository as an archived reference.

| Color | Hex | Use |
|---|---|---|
| Black Cherry | `#351E2A` | Identity, grounding backgrounds, primary text |
| Cherry Red | `#A83F55` | Incorrect labels, conflict, warnings |
| Butter Yellow | `#F2D98D` | Key insight and emphasis |
| Powder Blue | `#C7DCE8` | Calm backgrounds, social UI, visual correction cues |
| Warm Cream | `#F8F3EA` | Reading surfaces, cards, comments |
| Muted Sage | `#A8B5A0` | Understanding, reflection, corrections, solutions |

Typography uses Space Grotesk for headlines, DM Sans for dialogue and body copy, and IBM Plex Mono for small production labels. The bundled TTF files and individual SIL Open Font License notices are in `assets/`. Storyset characters and illustrated situations remain recognizable; recurring saturated source blues are remapped to Powder Blue or to a scene-specific palette role, while skin tones, dark outlines, proportions, and poses are preserved.

### Editorial visual language

The storyboard now uses an editorial composition system as well as the Cherry Cola colors: one clear focal point per frame, asymmetrical placement, variable card scale, large headline type, and restrained paper layers such as offset mats, narrow rules, and small color tabs. Scene 1 staggers the public-comment crops around the presenter; Scene 2C contrasts two offset statement panels; Scene 3 pairs each independent source illustration with a red label sticker and a sage correction card; Scene 5 uses a hero article plus compact and wide cards; Scene 6 alternates larger illustration panels. The same content stays editable as SVG layers.

Source SVGs may be recolored or adapted as needed. There is no percentage cap; keep character anatomy, proportions, pose, silhouette, and joints visually natural, and revise edits that look awkward at portrait playback size. No character art is generated or drawn from scratch.

## Short-video UI safe area

Important text stays inside **x=65–1015, y=269–1248** on the 1080 × 1920 canvas. The additional **y=1248–1536** band (15% of the frame) may contain secondary props and illustration, but no text or key message. The top 14% and bottom 20% remain background-only, as do the 6% side margins. The 20% bottom reserve is this storyboard's chosen layout; Meta's Reels video-ad guide recommends 35% and doesn't establish a universal organic-Reels measurement. TikTok safe zones vary with caption length and add-ons, while YouTube Shorts uses editor guides instead of a published fixed percentage. Read the [platform-source research note](../docs/research/short-video-portrait-safe-zones.md) before adapting exports to another placement.

The separate [Scene 2 motion study](motion.html) is a 35-second HyperFrames project built from the storyboard SVG layers and GSAP timelines. It animates the room, shelves, flowers, character and hand, comment scroll, hashtag cloud, and closing statements. The public page has HyperFrames playback and seek controls plus scene jumps; the project in `hyperframes/` keeps the root timeline and three editable scene compositions.

Its cuts now follow the Scene 2 voice-over: 02A · 00:30–00:45 carries the opening explanation and comments, 02B · 00:45–00:55 carries the benefit of learning psychology, and 02C · 00:55–01:05 carries “But here's the problem” and the closing statements. A gaslighting comment pops out and zooms on the left as that term is spoken.

## Revised scenes

### Scene 1 · The Hook · 00:00–00:30

One continuous Black Cherry composition isolates the woman’s `Character` object from Storyset’s *People Creating Robot · Rafiki* illustration. She is centered in a half-body crop; the robot, panels, background, pointer, and presenter frame are removed. The small tablet integrated with her hand pose stays. Four Warm Cream comment cards appear in sequence with Butter Yellow, Powder Blue, and Cherry Red accents; they use pseudonyms (Naya, Bagas, Rani, and Dito), generic avatars, and no platform marks.

The presenter source is [People Creating Robot · Storyset / Rafiki](https://storyset.com/illustration/people-creating-robot/rafiki), free with attribution. The woman is isolated from the `Character` object and cropped to a half-body view; her integrated tablet stays to preserve the source pose. Other illustration objects are excluded. Three short safe excerpts come from public Reddit comments. The narcissistic example is marked `TIRUAN (bukan komentar asli)` in the source audit because a safe matching public excerpt was not found. Every source lists its platform, URL, and access date in the Word and web boards. The names shown on the comment cards are pseudonyms, not the original account names.

### Scene 2B · Hashtag cloud

Fifty-six independently editable hashtags overlap and rotate across a Black Cherry frame. The six script terms are joined by fifty related terms. Three hero terms dominate the center; tags range from small supporting text to type eight times larger. Space Grotesk sets the six script terms, DM Sans carries medium tags, and IBM Plex Mono sets micro tags. The SVG groups keep their staggered entrances and build into the full-screen cloud. All three families use SIL Open Font License 1.1; their font files and notices are included with the editable source bundle.

### Scene 3 · When Normal Emotions Become Labels · 01:05–01:55

Three independent cases follow the source script. Each has a Powder Blue field, one existing source illustration on a Warm Cream editorial mat, a staggered Cherry Red mistaken-label sticker, and a separate Muted Sage correction card for the animator to reveal at “Padahal...”. Butter Yellow tabs mark focal details. There is no shared story between cases.

| Frame | Time | Visual |
|---|---|---|
| 03A | 01:05–01:20 | Message read without reply · `They're avoidant!` |
| 03B | 01:20–01:35 | Person cries after missing a target · `I'm depressed!` |
| 03C | 01:35–01:50 | Two people disagree · `You're gaslighting me!` |
| 03D | 01:50–01:55 | Centered text: `One behavior ≠ A psychological diagnosis.` |

Each case uses Powder Blue `#C7DCE8` behind the illustration. Corrections use Muted Sage with Black Cherry text; incorrect labels use Cherry Red with Warm Cream text. Source credits and links remain in the storyboard. Case 03B reuses the same Co-workers Raka as 4A, 4B, 4B2, and 4C; the target marker remains a separate composition layer.

The illustration layers now use distinct roles from the Scene 2 palette: 03A separates the Sage table and plant pot from the character's blue clothing; 03B uses Powder Blue for the window, Sage for the desk and cabinets, and a softer cool wall tone around Raka; 03C recolors the foliage Sage while preserving both characters. Source shapes, character poses, and proportions remain intact.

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

Scene 4A reuses the Co-workers · Rafiki base with Dina omitted. Frames 4B–4C reuse the complete illustration with both characters. Scene 4D is a separate Dina-only composition. Recoloring and composition edits are judged by visual continuity and natural character shapes, not by an element-count cap.

## Existing scenes kept in place

| Scene | Time | Frames |
|---|---|---|
| 2 · What Is Therapy Speak? | 00:30–01:05 | 02A–02C, plus six separate scroll comments in `scene-02-komponen.svg` |
| 5 · The Ethical Side of Psychology | 02:35–03:20 | 05 |
| 6 · How to Use Therapy Speak Wisely | 03:20–03:50 | 06 |
| 7 · Closing | 03:50–04:00 | 07 |

Scene 5 turns the canvas into a Warm Cream digital document page with a credited Storyset document illustration and four independently editable article cards. Their on-screen headlines match the script: `Pasal 9: Scientific knowledge`, `Pasal 15: Avoid harmful impacts`, `Pasal 28: Responsible public statements`, and `Pasal 31: Responsible communication through media`. Cherry Red marks article numbers; Powder Blue and Butter Yellow carry page details and icons.

Scene 6 uses a Butter Yellow field and three enlarged Warm Cream editorial cards with alternating illustration placement. Each card pairs one exact script checklist line with a separate existing Storyset illustration: Research Paper, Social Interaction, or To-do List. Cherry Red marks the step numbers; Powder Blue frames the artwork; a Muted Sage divider separates the sequence. The script's closing sentence about normal emotions stays in the voice-over and is not added as a fourth on-screen step.

Scene 7 pairs the existing Storyset Feeling Blue and Social Interaction illustrations to show sadness and social interaction before the closing type. The exact on-screen lines are `THINK BEFORE YOU LABEL.` and `Understand psychology. Use it responsibly.` The end screen includes the video title and an editable `CREATOR / CHANNEL` identity slot; the creator identity is not specified in the script or repository.

## Assets, attribution, and visual audit

- [People Creating Robot · Storyset / Rafiki](https://storyset.com/illustration/people-creating-robot/rafiki) supplies the Scene 1 presenter. It is free with attribution. The half-body crop, recolored clothing, and preserved integrated tablet keep her recognizable in the centered placeholder framing. Other source objects are not included in the scene.
- [Co-workers · Storyset / Rafiki](https://storyset.com/illustration/co-workers/rafiki) supplies the office illustration for 4A–4C; Dina's character object is omitted in 4A and 4C, and both characters appear in 4B–4B2. It also supplies Dina's 4D composition. Adapted characters retain recognizable proportions, pose, silhouette, and anatomy.
- [Co-workers · Storyset / Rafiki](https://storyset.com/illustration/co-workers/rafiki) supplies the Raka character used in 03B; the missed-target marker and correction are separate overlays.
- Scene 3 illustration sources are credited in the scene artwork and on the web and Word boards. Storyset assets are free with attribution; review the [Storyset terms](https://storyset.com/terms) for publishing.
- Scene 1 comment excerpts and their public URLs, platform, and access date appear in the web and Word source audit. Cards show pseudonyms rather than source account names; profile photos and platform brands do not appear. The fourth comment is explicitly marked as a synthetic example in the audit.
- Space Grotesk, DM Sans, and IBM Plex Mono fonts are included with their SIL Open Font License notices in `assets/` and are used in the editable storyboard. Caveat remains bundled for the existing HyperFrames Scene 2 motion study.
- Each standalone scene frame contains only the animation composition, source illustration, props, overlays, and on-screen text. Board titles, timecodes, footers, legends, credits, and production notes stay outside scene artwork.
- The updated 03B and Scene 4 SVG/PNG frames were rendered and visually inspected for character continuity and composition.

Open the [live editable web storyboard](https://nkurnia1031.github.io/video_hani/storyboard/), download the [Word storyboard](Storyboard_Therapy_Speak_Gone_Wrong.docx), or inspect the [portrait visual-audit contact sheet](previews/contact-sheet.png). Scene 06B's animation uses six generated transparent PNG poses based on the credited Storyset character references; the remaining character illustrations retain their downloadable SVG source art.
