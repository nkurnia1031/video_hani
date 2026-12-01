#!/usr/bin/env python3
"""Assemble the seven editable HyperFrames scene projects into one project."""

from __future__ import annotations

import html
import hashlib
import json
import re
import shutil
import zipfile
from html.parser import HTMLParser
from pathlib import Path


STORYBOARD = Path(__file__).resolve().parent
HYPERFRAMES = STORYBOARD / "hyperframes"
OUT = HYPERFRAMES / "full-film"
ZIP_OUT = HYPERFRAMES / "full-film-hyperframes-project.zip"

SCENES = [
    ("01", HYPERFRAMES / "scene-01", 29.196),
    ("02", HYPERFRAMES, 35.0),
    ("03", HYPERFRAMES / "scene-03", 51.296),
    ("04", HYPERFRAMES / "scene-04", 40.896),
    ("05", HYPERFRAMES / "scene-05", 60.456),
    ("06", HYPERFRAMES / "scene-06", 38.448),
    ("07", HYPERFRAMES / "scene-07", 15.984),
]


def root_block(document: str) -> tuple[str, str, str]:
    opening = re.search(r"<div\b(?=[^>]*\bid=[\"']root[\"'])[^>]*>", document, re.I)
    if not opening:
        raise ValueError("Project index has no #root element")
    depth = 1
    for match in re.finditer(r"</?div\b[^>]*>", document[opening.end():], re.I):
        token = match.group(0)
        if token.startswith("</"):
            depth -= 1
            if depth == 0:
                end = opening.end() + match.start()
                return opening.group(0), document[opening.end():end], document[end + len(token):]
        elif not token.rstrip().endswith("/>"):
            depth += 1
    raise ValueError("Unclosed #root element")


class CompositionLinks(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.sources: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        for key, value in attrs:
            if key == "data-composition-src" and value:
                self.sources.append(value)


def asset_tree(project: Path, scene: str, common_paths: set[str]) -> None:
    src = project / "assets"
    if not src.is_dir():
        raise FileNotFoundError(f"Missing assets: {src}")
    target_root = OUT / "assets" / f"scene-{scene}"
    for path in src.rglob("*"):
        if not path.is_file():
            continue
        relative = path.relative_to(src).as_posix()
        if relative in common_paths:
            continue
        target = target_root / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, target)


def rewrite_assets(text: str, scene: str, common_paths: set[str]) -> str:
    def rewrite(match: re.Match[str]) -> str:
        relative = match.group(1)
        root = "assets/common/" if relative in common_paths else f"assets/scene-{scene}/"
        return root + relative

    return re.sub(r"(?:\.\./)?assets/([^\"'\s)]+)", rewrite, text)


def collect_compositions(project: Path, index: Path, scene: str, common_paths: set[str]) -> None:
    document = index.read_text(encoding="utf-8")
    links = CompositionLinks()
    links.feed(document)
    for source in sorted(set(links.sources)):
        source_path = (project / source).resolve()
        source_path.relative_to(project.resolve())
        if not source_path.is_file():
            raise FileNotFoundError(source_path)
        target = OUT / "compositions" / f"scene-{scene}" / Path(source).name
        target.parent.mkdir(parents=True, exist_ok=True)
        text = rewrite_assets(source_path.read_text(encoding="utf-8"), scene, common_paths)
        text = text.replace(f'data-composition-src="{source}"',
                            f'data-composition-src="compositions/scene-{scene}/{Path(source).name}"')
        target.write_text(text, encoding="utf-8")


def root_composition(project: Path, index: Path, scene: str, common_paths: set[str]) -> tuple[str, str, str, str]:
    document = index.read_text(encoding="utf-8")
    root_open, content, remainder = root_block(document)
    style_match = re.search(r"<style\b[^>]*>([\s\S]*?)</style>", document, re.I)
    styles = style_match.group(1) if style_match else ""
    styles = re.sub(r"html\s*,\s*body\s*\{[^}]*\}", "", styles, flags=re.I)
    styles = "\n".join(line.rstrip() for line in styles.splitlines()).strip()
    root_match = re.search(r"data-composition-id=[\"']([^\"']+)[\"']", root_open)
    duration_match = re.search(r"data-duration=[\"']([^\"']+)[\"']", root_open)
    width_match = re.search(r"data-width=[\"']([^\"']+)[\"']", root_open)
    height_match = re.search(r"data-height=[\"']([^\"']+)[\"']", root_open)
    if not all((root_match, duration_match, width_match, height_match)):
        raise ValueError(f"Missing root metadata in {index}")
    composition_id = root_match.group(1)
    root_open = re.sub(r"\bid=[\"']root[\"']", f'id="root" class="scene-root scene-{scene}-motion-root"', root_open, count=1)
    root_open = re.sub(r"\sdata-start=[\"'][^\"']*[\"']", "", root_open)
    styles = styles.replace("#root{", f".scene-{scene}-motion-root{{")
    styles = rewrite_assets(styles, scene, common_paths)
    content = rewrite_assets("\n".join(line.rstrip() for line in content.splitlines()).strip(), scene, common_paths)
    for match in list(re.finditer(r'data-composition-src=["\']([^"\']+)["\']', content)):
        source = match.group(1)
        rewritten = f"compositions/scene-{scene}/{Path(source).name}"
        content = content.replace(f'data-composition-src="{source}"', f'data-composition-src="{rewritten}"')
    root_close_script = ""
    timeline_match = re.search(r"<script\b[^>]*>([\s\S]*?)</script>", remainder, re.I)
    if timeline_match:
        root_close_script = timeline_match.group(0)
    style_html = f"<style>{styles}</style>" if styles.strip() else ""
    composition = (
        "<!doctype html><template>" + style_html + root_open + content + "</div>"
        + root_close_script + "</template>"
    )
    duration = float(duration_match.group(1))
    return composition_id, f"compositions/scene-{scene}-motion.html", composition, f"{duration:.3f}"


def main_index(hosts: list[str], duration: float) -> str:
    root_children = "\n".join(hosts)
    return f'''<!doctype html>
<html lang="id">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=1080,height=1920,initial-scale=1">
  <title>Therapy Speak Gone Wrong · Full Film</title>
  <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.1/dist/gsap.min.js"></script>
  <style>
    *{{box-sizing:border-box}}
    html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#F8F3EA}}
    #root{{position:relative;width:100%;height:100%;overflow:hidden;background:#F8F3EA}}
    .clip{{position:absolute;inset:0;width:100%;height:100%;overflow:hidden}}
  </style>
</head>
<body>
  <div id="root" data-composition-id="full-film" data-start="0" data-duration="{duration:.3f}" data-width="1080" data-height="1920" data-fps="30">
{root_children}
  </div>
  <script>window.__timelines=window.__timelines||{{}};window.__timelines['full-film']=gsap.timeline({{paused:true}});</script>
</body>
</html>
'''


def build_readme(duration: float) -> str:
    return f'''# Project HyperFrames film penuh

Ini satu project HyperFrames editable berformat 9:16 yang menyusun Scene 1–7 secara berurutan. Setiap scene tetap memiliki komposisi, VO, musik, dan track SFX sendiri. Durasi timeline {duration:.3f} detik ({duration / 60:.2f} menit).

## Buka dan edit

Gunakan Node.js 22 atau lebih baru, ekstrak ZIP, lalu jalankan dari folder `full-film`:

```sh
npx --yes hyperframes@0.9.106 preview
```

Perintah preview membuka HyperFrames Studio di browser dengan timeline lengkap untuk memutar dan mengedit project. Komposisi scene ada di `compositions/scene-XX/`; urutan dan durasi slot ada di `index.html`. Media sumber dikelompokkan di `assets/scene-XX/`.

## Ekspor lokal saat siap

```sh
npx --yes hyperframes@0.9.106 render -o therapy-speak-gone-wrong.mp4
```

MP4 gabungan sengaja belum dirender di repo. `scene-01-trimmed.mp4` adalah footage Scene 1 setelah napas/jeda jelas dipotong dengan panduan waveform; file fixed asli juga disertakan di `assets/scene-01/video/`.
'''


def main() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "compositions").mkdir(parents=True)
    (OUT / "assets").mkdir(parents=True)
    assets_by_relative: dict[str, dict[str, Path]] = {}
    for _, project, _ in SCENES:
        for path in (project / "assets").rglob("*"):
            if path.is_file():
                relative = path.relative_to(project / "assets").as_posix()
                digest = hashlib.sha256(path.read_bytes()).hexdigest()
                assets_by_relative.setdefault(relative, {}).setdefault(digest, path)
    common_assets = {
        relative: next(iter(digests.values()))
        for relative, digests in assets_by_relative.items()
        if len(digests) == 1 and sum(1 for _, project, _ in SCENES if (project / "assets" / relative).is_file()) > 1
    }
    common_paths = set(common_assets)
    for relative, source in common_assets.items():
        target = OUT / "assets" / "common" / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)
    hosts: list[str] = []
    offset = 0.0
    for scene, project, scene_duration in SCENES:
        index = project / "index.html"
        asset_tree(project, scene, common_paths)
        if scene == "01":
            cut_map = OUT / "assets" / "scene-01" / "video" / "scene-01-cut-map.json"
            metadata = json.loads(cut_map.read_text(encoding="utf-8"))
            metadata["source"] = "scene-01-source-fixed.mp4"
            metadata["output"] = "scene-01-trimmed.mp4"
            cut_map.write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        collect_compositions(project, index, scene, common_paths)
        composition_id, path, composition, root_duration = root_composition(project, index, scene, common_paths)
        if abs(float(root_duration) - scene_duration) > 0.002:
            raise ValueError(f"Scene {scene} root duration changed: {root_duration}")
        (OUT / path).parent.mkdir(parents=True, exist_ok=True)
        (OUT / path).write_text(composition, encoding="utf-8")
        host_id = html.escape(composition_id, quote=True)
        hosts.append(
            f'    <div id="{host_id}" class="clip" data-composition-id="{host_id}" '
            f'data-composition-src="{path}" data-start="{offset:.3f}" '
            f'data-duration="{scene_duration:.3f}" data-track-index="0" '
            'data-track-kind="graphics" data-width="1080" data-height="1920"></div>'
        )
        offset += scene_duration
    (OUT / "index.html").write_text(main_index(hosts, offset), encoding="utf-8")
    (OUT / "package.json").write_text('''{
  "name": "therapy-speak-gone-wrong-full-film",
  "private": true,
  "type": "module",
  "scripts": {
    "preview": "npx --yes hyperframes@0.9.106 preview",
    "check": "npx --yes hyperframes@0.9.106 check",
    "render": "npx --yes hyperframes@0.9.106 render -o therapy-speak-gone-wrong.mp4"
  }
}
''', encoding="utf-8")
    (OUT / "hyperframes.json").write_text('''{
  "$schema": "https://hyperframes.heygen.com/schema/hyperframes.json",
  "registry": "https://raw.githubusercontent.com/heygen-com/hyperframes/main/registry",
  "paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"},
  "media": {"autoProxy": true},
  "authoringSkill": "hyperframes"
}
''', encoding="utf-8")
    (OUT / "README.md").write_text(build_readme(offset), encoding="utf-8")
    with zipfile.ZipFile(ZIP_OUT, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
        for path in sorted(OUT.rglob("*")):
            if path.is_file():
                archive.write(path, path.relative_to(HYPERFRAMES))
    print(f"Built {OUT} ({offset:.3f}s) and {ZIP_OUT} ({ZIP_OUT.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
