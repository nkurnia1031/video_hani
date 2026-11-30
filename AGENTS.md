## Agent skills

### Issue tracker

Issues live in this repository's GitHub Issues; use `gh`. See `docs/agents/issue-tracker.md`.

### Triage labels

Use the five default labels: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, and `wontfix`. See `docs/agents/triage-labels.md`.

### Domain docs

This is a single-context repo. See `docs/agents/domain.md`.

### Request workflow

- Route every request through the Ask Matt skill first. Follow its recommended flow and skill sequence, and tell the user which sequence applies before doing the work.
- For work in this repository, use `grill-with-docs` before each revision; outside a working directory, use `grill-me`. Carry the decisions from the interview into the change.
- During grill interviews, ask one question at a time and wait up to five minutes for the user's answer before continuing. Keep the current question pending if it is unanswered.
- If Ask Matt is unavailable, install it with `npx skills@latest add mattpocock/skills`, then use it.
- End every final response with a clickable demo link. Use the [live storyboard demo](https://nkurnia1031.github.io/video_hani/storyboard/); if it is unavailable, link the closest preview and say that no live demo is available.

### Storyboard illustrations

- Use existing downloadable Storyset SVGs for characters and illustrated situations. Any Storyset style may be used when it fits; prefer visual continuity with nearby scenes.
- Preserve character identity, anatomy, proportions, pose, and recognizable source shapes. Recolor or modify SVG components as needed to fit the current art direction; there is no percentage cap. Inspect the rendered result at scene size and keep edits that look natural. If an edit makes a character or illustration look awkward, revise the edit or choose a closer source asset. Do not generate character art or draw characters from scratch.
- Add audience-facing text, score cards, and backgrounds as separate composition layers around the source illustration.
- When a character holds a paper for themselves, orient the paper toward the character; put audience-readable grades or notes in a separate overlay.
- Credit each Storyset asset with its source link in the storyboard.

### Animation scene frames

- A standalone scene frame contains only the on-screen composition: its background, source illustration, props, overlays, and text that are part of the animation.
- Keep production-board titles, section labels, timestamps, footers, legends, asset credits, and production notes outside the scene artwork, in the storyboard page or document.
- Put the requested on-screen text in the final frame of a scene sequence unless the script calls for it earlier.

### Storyboard animation

- For any storyboard animation, read `docs/agents/story-animation.md` before planning transitions, object entrances, secondary object or body motion, music, or sound effects.
- When planning or editing motion or a virtual camera move, also use `.agents/skills/storyboard-motion-camera/SKILL.md`.
