#!/usr/bin/env python3
"""Apply VO-aligned word-by-word captions across all 19 HyperFrames compositions."""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
HYPERFRAMES = ROOT / "hyperframes"
CAPTIONS_JSON = ROOT / "vo_word_captions.json"

# (comp_id, voice_key, comp_path, host_start, host_duration, win_start, win_end, box_id)
# win_start / win_end are in voice_key audio seconds and partition each scene without overlap.
COMPOSITIONS = [
    ("scene-01", "01", HYPERFRAMES / "scene-01/compositions/scene-01.html", 0.0, 29.196, 0.0, 29.196, "caption-box"),
    ("scene-02a", "02", HYPERFRAMES / "compositions/scene-02a.html", 0.0, 15.520, 0.0, 15.520, "caption-box"),
    ("scene-02b", "02", HYPERFRAMES / "compositions/scene-02b.html", 15.520, 11.833, 15.520, 27.353, "caption-box"),
    ("scene-02c", "02", HYPERFRAMES / "compositions/scene-02c.html", 27.353, 7.647, 27.353, 35.000, "caption-box"),
    ("scene-03a", "03a", HYPERFRAMES / "scene-03/compositions/scene-03a.html", 0.0, 15.504, 0.0, 15.504, "scene-03a-caption-box"),
    ("scene-03b", "03b", HYPERFRAMES / "scene-03/compositions/scene-03b.html", 0.0, 15.504, 0.0, 15.504, "scene-03b-caption-box"),
    ("scene-03c", "03c", HYPERFRAMES / "scene-03/compositions/scene-03c-slow-heart-dina-sway.html", 0.0, 15.288, 0.0, 15.288, "scene-03c-caption-box"),
    ("scene-04a", "04", HYPERFRAMES / "scene-04/compositions/scene-04a.html", 0.0, 12.698, 0.0, 12.450, "caption-box"),
    ("scene-04b", "04", HYPERFRAMES / "scene-04/compositions/scene-04b.html", 12.269, 5.541, 12.450, 17.550, "caption-box"),
    ("scene-04b2", "04", HYPERFRAMES / "scene-04/compositions/scene-04b2.html", 17.381, 5.541, 17.550, 22.650, "caption-box"),
    ("scene-04c", "04", HYPERFRAMES / "scene-04/compositions/scene-04c.html", 22.493, 10.653, 22.650, 32.900, "caption-box"),
    ("scene-04d", "04", HYPERFRAMES / "scene-04/compositions/scene-04d.html", 32.717, 8.179, 32.900, 40.896, "caption-box"),
    ("scene-05a", "05", HYPERFRAMES / "scene-05/compositions/scene-05a.html", 0.0, 5.129, 0.0, 5.129, "caption-box"),
    ("scene-05b", "05", HYPERFRAMES / "scene-05/compositions/scene-05b.html", 5.129, 55.327, 5.129, 60.456, "caption-box"),
    ("scene-06a", "06", HYPERFRAMES / "scene-06/compositions/scene-06a.html", 0.0, 13.354, 0.0, 13.050, "caption-box"),
    ("scene-06b", "06", HYPERFRAMES / "scene-06/compositions/scene-06b.html", 12.816, 13.354, 13.050, 25.550, "caption-box"),
    ("scene-06c", "06", HYPERFRAMES / "scene-06/compositions/scene-06c.html", 25.270, 13.178, 25.550, 38.448, "caption-box"),
    ("scene-07a", "07", HYPERFRAMES / "scene-07/compositions/scene-07a.html", 0.0, 10.262, 0.0, 9.850, "caption-box"),
    ("scene-07b", "07", HYPERFRAMES / "scene-07/compositions/scene-07b.html", 9.590, 6.394, 9.850, 15.984, "caption-box"),
]


def group_words(words: list[dict], max_words: int = 5, max_chars: int = 34) -> list[list[dict]]:
    """Group consecutive words into compact 3-5 word short-video capsules."""
    groups: list[list[dict]] = []
    cur: list[dict] = []
    chars = 0

    for idx, w in enumerate(words):
        text = w["word"]
        add_len = len(text) + (1 if cur else 0)
        pause = (w["start"] - cur[-1]["end"]) if cur else 0.0
        prev_word = cur[-1]["word"] if cur else ""
        prev_hard_punct = bool(re.search(r"[.?!:]$", prev_word))
        prev_soft_punct = bool(re.search(r"[,;]$", prev_word))

        should_break = False
        if cur:
            if prev_hard_punct:
                should_break = True
            elif pause >= 0.34 and len(cur) >= 2:
                should_break = True
            elif prev_soft_punct and (len(cur) >= 3 or chars >= 22):
                should_break = True
            elif len(cur) >= max_words or (chars + add_len > max_chars and len(cur) >= 2):
                should_break = True

        if should_break:
            groups.append(cur)
            cur = []
            chars = 0
            add_len = len(text)

        cur.append(w)
        chars += add_len

    if cur:
        groups.append(cur)

    # Avoid lonely 1-word trailing group if merging stays within safe compact width
    merged: list[list[dict]] = []
    for g in groups:
        if (
            len(g) == 1
            and merged
            and not re.search(r"[.?!:]$", merged[-1][-1]["word"])
            and (g[0]["start"] - merged[-1][-1]["end"]) < 0.30
            and len(merged[-1]) <= max_words
            and len(" ".join(x["word"] for x in merged[-1] + g)) <= 40
        ):
            merged[-1].extend(g)
        else:
            merged.append(g)
    return merged


def build_caption_markup(comp_id: str, box_id: str, groups: list[list[dict]], host_start: float, host_dur: float, win_end: float) -> str:
    is_s3 = comp_id.startswith("scene-03")
    max_local_end = min(host_dur - 0.08, (win_end - host_start) - 0.04)
    parts = [
        f'<div class="caption-box" id="{box_id}" aria-label="Caption kata demi kata diselaraskan langsung dengan audio VO">'
    ]
    serial = 0
    for gi, g in enumerate(groups, 1):
        local_words = []
        for w in g:
            ws = max(0.02, w["start"] - host_start)
            we = max(ws + 0.08, w["end"] - host_start)
            ws = min(ws, max(0.02, max_local_end - 0.14))
            we = min(we, max_local_end)
            local_words.append((ws, we, w["word"]))

        g_start = local_words[0][0]
        if gi < len(groups):
            next_start = max(0.02, groups[gi][0]["start"] - host_start)
            natural_end = local_words[-1][1] + 0.22
            g_end = min(natural_end, max(local_words[-1][1] + 0.04, next_start - 0.05), max_local_end)
        else:
            g_end = min(local_words[-1][1] + 0.28, max_local_end)

        g_dur = max(0.22, g_end - g_start)
        extra_group_attr = ' data-layout-allow-overlap="true"' if is_s3 else ""
        extra_word_attr = ' data-layout-allow-overflow="true"' if is_s3 else ""
        parts.append(
            f'<div class="caption-group"{extra_group_attr} id="{comp_id}-caption-{gi:02d}" '
            f'data-caption-start="{g_start:.3f}" data-caption-duration="{g_dur:.3f}">'
            '<div class="caption-line">'
        )
        for ws, we, word_txt in local_words:
            serial += 1
            enc = html.escape(word_txt)
            parts.append(
                f'<span class="caption-word"{extra_word_attr} id="{comp_id}-word-{serial:03d}" '
                f'data-word="{enc}" data-word-start="{ws:.3f}" data-word-end="{we:.3f}">'
                f'<span class="word-ink">{enc}</span></span>'
            )
        parts.append("</div></div>")
    parts.append("</div>")
    return "".join(parts)


def build_caption_js(box_id: str) -> str:
    return f"""
// VO-synced word-by-word captions (unscaled composition clock)
const captionGroups=Array.from(document.querySelectorAll('#{box_id} .caption-group'));
if(captionGroups.length){{
  const firstStart=Number(captionGroups[0].dataset.captionStart);
  const lastGroup=captionGroups[captionGroups.length-1];
  const lastEnd=Number(lastGroup.dataset.captionStart)+Number(lastGroup.dataset.captionDuration);
  tl.fromTo('#{box_id}',{{opacity:0,y:10}},{{opacity:1,y:0,duration:.14,ease:'power2.out'}},Math.max(0,firstStart-.05));
  captionGroups.forEach(group=>{{
    const start=Number(group.dataset.captionStart), duration=Number(group.dataset.captionDuration);
    const words=Array.from(group.querySelectorAll('.caption-word'));
    const widths=words.map(word=>Math.ceil(word.querySelector('.word-ink').getBoundingClientRect().width)+14);
    tl.fromTo(group,{{opacity:0,y:7}},{{opacity:1,y:0,duration:.09,ease:'power2.out'}},Math.max(0,start-.03));
    words.forEach((word,index)=>{{
      const at=Number(word.dataset.wordStart);
      const wEnd=Number(word.dataset.wordEnd);
      const wDur=Math.max(.08,wEnd-at);
      const ink=word.querySelector('.word-ink');
      tl.to(word,{{width:widths[index],opacity:1,duration:Math.max(.035,Math.min(.14,wDur*.72)),ease:'power2.out'}},at);
      tl.fromTo(ink,{{color:'#F2D98D',y:3,scale:1.05}},{{color:'#F8F3EA',y:0,scale:1,duration:Math.min(.22,Math.max(.12,wDur*.85)),ease:'back.out(1.3)'}},at+.02);
    }});
    const end=start+duration;
    const fadeAt=Math.max(start+.08,end-.10);
    tl.to(group,{{opacity:0,y:-5,duration:.10,ease:'power1.in'}},fadeAt)
      .set(group,{{visibility:'hidden'}},end);
  }});
  tl.to('#{box_id}',{{opacity:0,duration:.12,ease:'power1.in'}},Math.max(.1,lastEnd-.04));
}}
"""


def replace_caption_div(doc: str, box_id: str, new_markup: str) -> str:
    pattern = re.compile(
        rf'<div\s+class="caption-box"\s+id="{re.escape(box_id)}"[\s\S]*?(?=\n?</div>\s*\n?<script>)',
        re.MULTILINE,
    )
    m = pattern.search(doc)
    if not m:
        raise ValueError(f"Could not find caption-box #{box_id}")
    return doc[: m.start()] + new_markup + doc[m.end() :]


def replace_caption_js(doc: str, box_id: str, new_js: str) -> str:
    # Remove any existing caption JS block in <script>...</script>
    script_m = re.search(r"(<script>)([\s\S]*?)(</script>)", doc)
    if not script_m:
        raise ValueError("Missing <script> tag")
    body = script_m.group(2)

    # Remove old Scene 3 style caption block
    body_new = re.sub(
        r'\s*tl\.fromTo\(["\']#' + re.escape(box_id) + r'["\'][\s\S]*?\.set\(["\']#' + re.escape(box_id) + r'["\'][^;]*;\s*',
        "\n",
        body,
    )
    # Remove old standard caption block (const captionGroups ... tl.to('#caption-box'...))
    body_new = re.sub(
        r'\s*(?://[^\n]*\n)?const captionGroups=Array\.from\(document\.querySelectorAll\(["\']#'
        + re.escape(box_id)
        + r' \.caption-group["\']\)\);[\s\S]*?tl\.to\(["\']#'
        + re.escape(box_id)
        + r'["\'][^;]*;\s*\}?\s*',
        "\n",
        body_new,
    )
    if body_new == body:
        raise ValueError(f"Failed to strip existing caption JS for #{box_id}")

    # Insert new caption JS right before window.__timelines[...] = tl;
    reg_m = re.search(r"\n?\s*window\.__timelines\[", body_new)
    if not reg_m:
        raise ValueError("Missing window.__timelines registration")
    body_final = body_new[: reg_m.start()] + "\n" + new_js.strip() + "\n" + body_new[reg_m.start() :]
    return doc[: script_m.start(2)] + body_final + doc[script_m.end(2) :]


def main() -> None:
    data = json.loads(CAPTIONS_JSON.read_text(encoding="utf-8"))
    assigned_counts: dict[str, int] = {}

    for comp_id, vkey, path, host_start, host_dur, win_start, win_end, box_id in COMPOSITIONS:
        words = [w for w in data[vkey] if win_start <= w["start"] < win_end]
        assigned_counts[vkey] = assigned_counts.get(vkey, 0) + len(words)
        groups = group_words(words)

        doc = path.read_text(encoding="utf-8")
        # Ensure Scene 3 caption-group centers single-line compact capsules cleanly
        if comp_id.startswith("scene-03"):
            doc = doc.replace(
                ".caption-group{position:absolute;inset:8px 20px;display:flex;flex-direction:column;justify-content:center;gap:3px;width:auto;opacity:0}",
                ".caption-group{position:absolute;inset:8px 20px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;width:auto;opacity:0}",
            )

        markup = build_caption_markup(comp_id, box_id, groups, host_start, host_dur, win_end)
        doc = replace_caption_div(doc, box_id, markup)
        doc = replace_caption_js(doc, box_id, build_caption_js(box_id))
        path.write_text(doc, encoding="utf-8")
        print(f"Updated {comp_id:10s}: {len(words):3d} words -> {len(groups):2d} groups  ({path.relative_to(ROOT)})")

    print("\nWord coverage check (assigned vs total):")
    for vkey, ws in data.items():
        got = assigned_counts.get(vkey, 0)
        status = "OK" if got == len(ws) else "MISMATCH!"
        print(f"  Scene {vkey:3s}: {got:3d}/{len(ws):3d}  {status}")
        if got != len(ws):
            raise RuntimeError(f"Word count mismatch in {vkey}: {got} != {len(ws)}")


if __name__ == "__main__":
    main()
