# Scene 2 Rive port

The editable Rive projects are `scene-02a`, `scene-02b`, and `scene-02c`. Each artboard is 1080×1920 and uses vector shapes adapted from the existing Storyset and storyboard SVG assets. Caption images contain the exact phrase text used in the matching HyperFrames composition.

Render the comparison video after rendering the shared HyperFrames mix:

```bash
python3 storyboard/rive/render_scene2.py \
  --hyperframes-mp4 storyboard/hyperframes/rendered/scene-02-hyperframes.mp4
```

The capture script needs the Rive CLI, Xvfb, FFmpeg, and Pillow. It pauses each Rive project and advances two Rive frames for every 30 fps output frame, capturing the actual Rive window at 720×1280 through Pillow's X11 capture. The CLI's own rapid screenshot command can omit complex vector layers in this software-rendered environment, so the script reads the visible window after each step.

To capture Rive while the HyperFrames video is rendering, run the first command with `--capture-only`; once the shared mix is ready, run the normal command with `--reuse-frames`.

The final Rive video adds plum and cream fades at the two scene boundaries, then copies the HyperFrames audio stream without re-encoding so VO, music, and SFX are identical. HyperFrames keeps its own 1080×1920 render and iris transitions. The comparison page labels these implementation differences.
