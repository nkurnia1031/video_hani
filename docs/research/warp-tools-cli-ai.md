# 2D character warp tools with CLI or AI workflows

**Researched:** 2026-11-30
**Scope:** Alternatives to Adobe Animate Asset Warp for the storyboard's SVG character animation; prioritizes CLI or AI operation, then deformation and overlap control.

## Findings

### Rive: best candidate for a CLI/AI pilot

Rive combines an agent-oriented CLI with a dedicated character editor. Its CLI works with text-based Rive Markup Language (RML), compiles `.riv` and `.rev` files, and can inspect or test results. Rive documents a built-in AI Agent in the Editor and a separate CLI workflow for coding agents. The character editor supports SVG/vector art, bones, meshes, weights, inverse kinematics, and animated draw order. This makes Rive the closest match to both requested constraints: editable 2D deformation and agent-assisted CLI authoring.

There is a practical caveat: Rive's character-animation documentation describes rigging and weighting as Editor workflows, and its CLI guidance says to inspect bones, weights, and IK in the Editor. So an AI agent can build and iterate on Rive projects, but we should not assume it will produce a clean, production-ready weighted mesh rig with no visual correction. The CLI is currently listed under Early Access downloads.

### OpenToonz Plastic: strongest explicit overlap controls

OpenToonz Plastic builds a triangular mesh and skeleton for a drawing, then deforms that mesh during animation. Its skeleton includes a per-vertex stacking order, specifically documented for simulating overlapping limbs. That is a direct fit for an arm that must sit behind the torso while remaining in front of a leg. The tool also exposes angle bounds and rigidity controls.

The documented setup is through the Plastic tool in the OpenToonz interface. I found no first-party documentation showing that mesh and skeleton authoring are exposed as a comparable CLI workflow, so it is a strong manual 2D warp option but a weaker fit for the requested CLI/AI operation.

### Blender: flexible headless automation, with more setup

Blender supports deformation through armatures and Grease Pencil modifiers such as armature, hook, and lattice. Its Python API and background command-line mode can automate rig creation, animation, and renders; a coding agent can author those scripts. This is a capable route when repeatable scripting matters, but it is a general 2D/3D tool rather than a ready-to-use character puppet workflow. Expect more setup for SVG conversion, weights, depth ordering, and visual cleanup. I found no first-party AI character-rigging feature.

## Recommendation for the current AniCraft result

The reported hand/arm overlap sounds like a draw-order issue before it sounds like a warp limitation. To show the arm behind the torso but in front of the leg, the affected artwork needs to be separated into draw-orderable parts and stacked in the intended order: leg behind, arm, torso in front. First check whether the current AniCraft rig/import lets us reorder or split those SVG parts. If so, that is likely the smallest correction.

If the current rig cannot express the required overlap cleanly, test Rive on a duplicate of the character: use the CLI/agent to scaffold the file, then visually inspect the bone weights and draw order in the Editor before considering any production migration. OpenToonz Plastic is the alternative when explicit per-vertex limb stacking is more important than CLI control.

## Sources

1. Rive, [Rive CLI overview](https://rive.app/docs/cli/overview): CLI project creation, build, inspect, and headless test workflow.
2. Rive, [RML](https://rive.app/docs/runtimes/advanced-topic/rml): text-based scene format; RML compiles to `.riv` or `.rev` and is intended for coding-agent workflows.
3. Rive, [AI Agent vs CLI](https://rive.app/docs/editor/ai/agent-vs-cli): distinction between the built-in Editor agent and coding agents operating on project files through CLI.
4. Rive, [character animation](https://rive.app/use-cases/character-animation): SVG import and character rigging with bones, meshes, IK, and weights.
5. Rive, [Rive vs Spine](https://rive.app/rive-vs-spine): notes that agent-authored rigs should be checked in the Editor for bones, weights, and IK.
6. Rive, [downloads](https://rive.app/downloads): currently lists the CLI in Early Access.
7. OpenToonz, [Plastic tool documentation](https://opentoonz.readthedocs.io/_/downloads/en/latest/pdf/), Chapter 18: triangular mesh, skeleton, rigidity, angle bounds, and per-vertex stacking order to simulate overlapping limbs.
8. Blender, [Grease Pencil armature modifier](https://docs.blender.org/manual/en/5.3/grease_pencil/modifiers/deform/armature.html), [hook modifier](https://docs.blender.org/manual/en/5.0/grease_pencil/modifiers/deform/hook.html), [lattice modifier](https://docs.blender.org/manual/en/4.4/grease_pencil/modifiers/deform/lattice.html), and [command-line arguments](https://docs.blender.org/manual/en/latest/advanced/command_line/).

This comparison is based on first-party documentation. The recommendation for the reported AniCraft overlap is an inference from the described visual symptom; the actual scene has not been changed in this research step.
