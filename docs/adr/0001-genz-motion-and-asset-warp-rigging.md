# Use Deterministic SVG Bezier Morphing and Nested Joint Chains for Asset-Warp Character Motion

HyperFrames renders compositions in headless Chrome by seeking a paused GSAP timeline frame-by-frame, which forbids non-deterministic timers and external runtime mesh plugins. To deliver Adobe Animate Asset Warp–style character motion—such as bending forward, lowering legs, and expressive pose shifts—alongside Snappy Editorial Gen Z pacing, we use GSAP `attr: { d }` cubic-Bezier path morphing paired with nested multi-bone `<g>` joint chains and finite `yoyo` holds.

## Considered Options

- **Rigid single-part rotation**: Simple to author, but produces visible cut-out seams when bending a torso or lowering a raised leg.
- **Swap-only static Storyset SVGs**: Preserves illustration anatomy, but feels static between swaps and lacks continuous bending motion.
- **Deterministic SVG Bezier morphing + nested joint chains**: Smoothly deforms vector silhouettes and keeps joints attached at every seeked frame.

## Consequences

- Animated character paths that morph via `attr: { d }` must maintain matching SVG path command topologies between start and target poses.
- Every morph and camera Micro-Punch must be verified via `hyperframes check` and multi-timestamp snapshots to confirm joint attachment and VO-Safe Zone legibility.
