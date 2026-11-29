---
name: storyboard-motion-camera
description: Design or refine natural secondary motion, object animation, transitions, and virtual camera moves for the Therapy Speak Gone Wrong storyboard and its 9:16 HyperFrames players.
metadata:
  short-description: Storyboard motion and camera direction
---

# Storyboard Motion and Camera

Use this skill when animating the existing storyboard illustrations or planning camera movement for this project. Keep the script, composition, and source character design intact; make motion clarify the current VO beat.

## Motion direction

- Give each move a cause and a landing: anticipation, main action, follow-through, then a readable settle. Offset related elements so they do not all start and stop together.
- Use eased curves for people, plants, cards, and camera moves. Sine easing suits quiet breathing or sway; stronger ease-out or a small overshoot suits a deliberate reveal. Keep mechanical motion, such as a feed scroll, consistent with the interface action.
- Use secondary motion selectively: a hand follows a gesture, leaves respond while the pot stays planted, a paper edge settles after a page turn, or a character's torso breathes. Keep amplitudes small enough to preserve the illustration's anatomy and silhouette.
- Animate a body part only when its path has a credible pivot and remains attached. For a small head gesture, rotate the head pieces together around the neck by at most 2–3° and let the shoulders or back support the pose; avoid forward/back translation that makes the neck look detached. Let a conversational arm lead from the shoulder, with the forearm and hand following at separate, smaller angles. Use readable arm gestures around 6–12° and back motion around 2–4° when the source pose allows it.
- Keep held objects and planted pots anchored. Animate a phone at the wrist only within its grip; animate plant leaves or branches from their stem while the pot and base stay still. Offset phases and amplitudes across plants so they do not sway in unison, and let foliage continue through its full scene beat.
- For checklist beats, reveal an empty check box first, then its point of advice, then draw or pop the check mark after the words are readable. Reset the next scene's checklist to empty. Rotate interlocking gears around their actual centers in alternating directions, with the smallest gear turning fastest.
- Give each beat a motion hierarchy: one primary action, a few supporting motions, and stillness around important copy. Do not keep the whole frame in constant motion.
- Preserve existing approved motion and exact VO captions. Do not paraphrase, retime script meaning, or obscure the captions with characters, props, or camera movement.

## Virtual camera

- Move the camera only for a story reason: establish space, redirect attention, emphasize a named detail, follow an action, or connect two compositions. Decide the focal point, starting frame, destination frame, and hold before choosing tween values.
- A 2D SVG scale-and-translate is a virtual zoom/reframe. Call it a dolly or parallax move only when separately layered foreground and background elements visibly create depth. Prefer one restrained push or pull over repeated drifting.
- Ease into and out of a camera move. Let the new framing settle long enough to read dialogue, correction cards, and the active caption. Keep key text inside the project's safe area throughout the move.
- For a camera group with focal point `(fx, fy)`, scale `s`, and desired screen offset `(dx, dy)`, an SVG transform can keep that point anchored with translation `(fx * (1 - s) + dx, fy * (1 - s) + dy)` followed by `scale(s)`. Use the actual scene coordinates and verify the beginning, midpoint, peak, and end; do not copy another scene's anchor blindly.
- Connect scenes with a visible match when possible: carry a prop, silhouette, color block, or direction of travel into the next frame. Use a cut, wipe, or iris only when its timing supports the VO and does not interrupt a readable point.

## HyperFrames implementation

- Keep animation deterministic and seekable in the composition's paused GSAP timeline. Animate stable SVG IDs and separate object layers; avoid timers, runtime randomness, and unbounded repeats. Use finite repeats that end in the intended rest pose.
- Avoid stacking a camera transform on an element that already has another transform unless the composition explicitly nests the transforms. Keep a single owner for each animated transform and update camera state from one tween.
- Keep the frame's aspect ratio and caption placement unchanged. Never solve a camera crop by stretching a character or changing the illustration's proportions.
- Before delivery, inspect actual rendered samples at the start, midpoint, action peak, settle, and end. Check the attachment points and caption legibility while the camera is moving, not just in a still pose. Run the project's HyperFrames browser check after editing a composition.

## Research basis

These are the motion principles adapted for the project's flat SVG artwork and seekable timelines:

- LottieFiles' animation guide covers anticipation, follow-through and overlapping action, slow-in/slow-out, arcs, secondary action, and timing: [A Guide to Motion Design](https://lottiefiles.com/blog/tips-and-tutorials/guide-to-motion-design).
- LottieFiles explains that eased interpolation creates acceleration and deceleration, while linear motion tends to feel mechanical; its easing guidance distinguishes soft Sine curves from stronger cubic and overshoot curves: [Easing](https://docs.lottiefiles.com/en/creator/07_animation/easing) and [Easing Editor](https://lottiefiles.com/blog/working-with-lottie-animations/easing-editor-give-your-animations-the-flow-they-deserve).
- Film-sequence guidance recommends giving a pan, zoom, or tilt a logical starting point and a visual destination, then holding the payoff: [Shooting a Sequence](https://faculty.wagner.edu/storytelling/files/2012/12/Kobre_Shooting-a-Sequence.pdf).
- An introductory cinematography text distinguishes camera travel from lens zoom and describes tracking/dolly moves as a way to follow or explore action: [Cinematography](https://open.library.okstate.edu/introfilmtv/part/cinematography/).
