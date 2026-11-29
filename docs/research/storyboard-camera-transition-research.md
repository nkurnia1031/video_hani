# Camera and transition research for Scenes 4–7

**Researched:** 2026-11-29  
**Project:** *Therapy Speak Gone Wrong*, portrait 9:16 animated explainer  
**Scope:** Motivated camera movement, visual match transitions, readable beat pacing, and applying those ideas to Scenes 4–7. These are production recommendations inferred from the sources below, not rules that every film must follow.

## Findings

### Motivate the camera move

Camera movement should reveal or emphasize something the narration has made important. The university-hosted cinematography chapter treats a move as having a clear start and destination, and warns that speed affects viewer comfort. The research paper *Principles of Cinematography* likewise encodes camera movement as purposeful, keeps the screen direction stable across a dialogue axis, and has the actor lead while the camera follows. For this explainer, each push, pan, or pull-back should land on the next causal consequence, with a short settle that lets the viewer read it.

### Link shots through shape or action

Adobe's match-cut guide describes links through similar image, sound, or movement, and recommends using them with a clear storytelling purpose. A held shape can therefore carry the viewer from one beat to the next: a thought bubble becomes a dialogue bubble; the rectangular label becomes a phone post; a page edge becomes a sequence of article cards; a checkbox tick leads into the next step. A transition should preserve enough position and movement continuity to read as one story, while a new camera scale or view marks a meaningful change.

### Use timelines to choreograph, not merely stack, movement

GSAP's official timeline documentation supports named labels, relative starts, overlaps, and nested timelines. This makes it practical to synchronize a camera move with an object hand-off, and then let text settle after the image arrives. Each beat should have a clear entrance, action, and readable hold; secondary motion can overlap the entrance but should not compete with the VO's key phrase.

## Application to this storyboard

| Scene | Narration job | Camera and transition recommendation |
|---|---|---|
| **4 · Why does it matter?** | One label creates a chain: self-misunderstanding → conflict → label applied to Dina → stigma → overreaction and doubt. | Begin on Raka's thought bubble and a restrained push-in as he misreads sadness. Let the bubble drift into the meeting composition and resolve as a two-shot, keeping Raka on the same side of frame and Dina opposite him. Match the angular label stamp to the rectangular warning post; the post's notifications then travel outward as the camera pulls back to reveal Dina's isolation. Keep the movement concentrated at causal hand-offs and settle on the final line. Avoid a disorienting dolly-zoom: the source describes it as a strong device for shock or anxiety, while this scene needs legibility and ambiguity. |
| **5 · The ethical side of psychology** | Explain four code articles in the order named by the VO. | Make a physical book cover the opening focal point. Push toward the cover, then follow the page-turn action into the first article. Let each new point occupy a page/card-sized area with a readable hold; use the moving page edge as the graphic match between Pasal 9, 15, 28, and 31. Keep the camera mostly steady while the content is being read, then pull back to show the complete book and the closing thought. |
| **6 · How to use therapy speak wisely** | Three distinct actions: understand before labeling; describe behavior instead of diagnosing; know the limits of social-media education. | Treat each numbered checklist item and its matching illustration as a self-contained mini-scene. A completed check or paper edge can motivate the lateral hand-off to the next card. Use one camera move per hand-off, then hold the current illustration and line while the VO explains it. The final line about allowing normal emotions should bridge into the closing scene rather than become a fourth checklist item. |
| **7 · Closing** | Recap: psychology helps understanding; understand before speaking; emotions and behaviors do not always need labels; invite curiosity and kindness. | Start with the familiar Scene 2 hashtag cloud. Let the tags lose opacity and separate, then use their remaining circles/letter shapes as a graphic match into a row or mosaic of human faces with varied expressions. Reveal people before the closing words, and keep the final title and support line still long enough to read. Carry the music/ambience across the visual match if it remains appropriate; do not add camera motion once the closing statement has landed. |

### Timing and continuity notes

- Scene 4 has 40 seconds across five VO segments; give the cause-and-effect hand-offs the motion, and protect the final segment's hold for “Don't reduce people to labels.”
- Scene 5 has 45 seconds and four article references; stagger entries to the spoken order rather than showing all four at once.
- Scene 6 has 30 seconds and three checklist steps; reserve a brief readable landing for each mini-scene.
- Scene 7 has only 10 seconds; the word-cloud-to-faces transition must be concise so the final two on-screen lines have room to land.
- In the Raka/Dina exchange, keep the established left/right screen geography unless a neutral transition visibly resets the composition.
- These durations and shot choices are editorial inferences from the supplied script; the VO wording stays unchanged.

## Sources

1. Mike Kobré, *Videojournalism: Multimedia Storytelling*, Chapter 10, “Shooting a Sequence” (university-hosted PDF). Covers motivated pans/zooms, a clear destination for a move, and measured movement speed. [Open the chapter](https://faculty.wagner.edu/storytelling/files/2012/12/Kobre_Shooting-a-Sequence.pdf).
2. David B. Christianson, Sean E. Anderson, Li-wei He, David H. Salesin, Daniel S. Weld, and Michael F. Cohen, “Declarative Camera Control for Automatic Cinematography” (AAAI 1996), especially its “Principles of Cinematography” section. Describes line-of-interest continuity, keeping screen direction consistent, and letting actor movement lead camera follow. [Read the paper](https://grail.cs.washington.edu/wp-content/uploads/2015/08/dccl-aaai96.pdf).
3. Adobe, “Master the match cut for creative transitions.” Describes graphic, action, and audio match cuts and the role of matching composition, movement, and timing. [Read the guide](https://www.adobe.com/creativecloud/video/post-production/cuts-in-film/match-cut.html).
4. Adobe, “Dolly zoom effect: What is it and how to use it in film.” Explains that the effect combines camera movement and an opposing lens zoom to distort background perspective and can signal tension or emotional disorientation. [Read the guide](https://www.adobe.com/uk/creativecloud/video/production/cinematography/camera-shots-and-angles/dolly-zoom-shot.html).
5. GSAP, `gsap.timeline()` documentation. Documents labels, relative insertion points, overlaps, and nested timelines for synchronizing an editable animation sequence. [Read the docs](https://gsap.com/docs/v3/GSAP/gsap.timeline/).

Accessed 2026-11-29.
