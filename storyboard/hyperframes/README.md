# Scene 2–3 · HyperFrames source

This folder contains the editable 35-second Scene 2 project for Therapy Speak Gone Wrong. The nested `scene-03/` folder is a separate 50-second HyperFrames project, loaded by the same web page. Both compositions use the storyboard's 9:16 portrait frame (1080×1920) and Cherry Cola Editorial system.

- `index.html` is the 1080×1920 root timeline. It sequences three portrait compositions.
- compositions/scene-02a.html animates the existing room SVG, props, person, phone, and ten comments. The character and chair are composed in the lower-right from the beginning, about 5% above the bottom edge; the opening camera centers the full seated figure, then pulls back over 3.2 seconds to reveal the room with the pair still there. The handset grows into a centered feed that is 20% larger while its screen content fades in during the tween. A 555 px gaslighting-comment card pops out below the phone on the left with clear spacing from both the phone and character. A small linked forearm-and-phone motion keeps the character engaged with the phone.
- compositions/scene-02b.html animates the existing layered hashtag cloud.
- compositions/scene-02c.html reveals the two existing closing statements.
- ../motion.html embeds the root composition with the HyperFrames web player, provides scene jump buttons, and has fullscreen controls for both portrait players.
- scene-03/index.html is the 50-second Scene 3 root timeline. It sequences three separate 15-second cases and the 5-second closing frame.
- scene-03/compositions/scene-03a.html through scene-03d.html animate the four existing Scene 3 SVG frames. Their source SVGs are copied unchanged into scene-03/assets/scenes/ for local composition loading.
- Scene 3 captions reproduce the PDF voice-over verbatim and reveal word by word with a Butter Yellow active-word tween. Timing is an editable simulation; no voice recording is embedded.
- Both players share ../motion.html and provide separate seek, play, and section controls. Scene 3 has its own root project so each sequence can play without overlapping timelines or audio.

Edit the SVG layer markup and paused GSAP timelines inside each composition's template. The character and room illustration comes from the existing, credited Storyset Feed · Rafiki asset; no character art was generated. Scene 3 uses the existing Texting, Student Stress, and Couple Stress Storyset SVGs without redrawing their characters. Added comments were brought over from the editable Scene 2 source SVG. Local fonts are Space Grotesk for headlines, DM Sans for captions and body copy, and IBM Plex Mono for supporting labels; their OFL files are in each project's `assets/fonts/` folder.

For a local HyperFrames Studio preview, use the installed HyperFrames CLI. The project pins CLI 0.9.99 for reproducibility. The static web player loads GSAP and @hyperframes/player from jsDelivr.
