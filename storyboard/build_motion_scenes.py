#!/usr/bin/env python3
"""Build seekable HyperFrames players for Scenes 1 and 4–7 and exact-VO captions in Scenes 2 and 4–7."""
from __future__ import annotations

from copy import deepcopy
from html import escape
from pathlib import Path
import json
import re
import shutil
import xml.etree.ElementTree as ET

import build_storyboard as board


ROOT = Path(__file__).resolve().parent
PROJECTS = ROOT / "hyperframes"
SVG_NS = board.SVG_NS
ET.register_namespace("", SVG_NS)

SCENE2_VO = [
    "Di era social media, istilah psikologi semakin sering kita dengar. Mulai dari toxic relationship, gaslighting, trauma, sampai narcissistic behavior. Fenomena ini sering disebut sebagai therapy speak, yaitu penggunaan istilah yang berasal dari dunia psikologi atau terapi dalam percakapan sehari-hari.",
    "Actually, there's nothing wrong with learning psychological terms. Justru, memahami psikologi bisa membantu kita mengenali emosi, memahami perilaku, dan membangun hubungan yang lebih sehat.",
    "But here's the problem: ketika istilah-istilah tersebut digunakan tanpa memahami maknanya, kita bisa salah menilai diri sendiri maupun orang lain.",
]

MUSIC = "assets/music/cylinder-five-chris-zabriskie.ogg"
SFX = {
    "pop": "assets/sfx/interface/drop_001.ogg",
    "soft": "assets/sfx/interface/drop_002.ogg",
    "impact": "assets/sfx/impact/impactSoft_medium_001.ogg",
    "impact2": "assets/sfx/impact/impactSoft_medium_004.ogg",
    "storm": "assets/sfx/atmosphere/storm-01-building-rumble.ogg",
}


def duration_from_frame(frame: dict) -> int:
    return board.frame_duration(frame)


def svg_tag(name: str) -> str:
    return f"{{{SVG_NS}}}{name}"


def add_caption_markup(prefix: str, text: str, duration: float) -> str:
    words = re.findall(r"\S+", text)
    chunks: list[list[str]] = []
    current: list[str] = []
    char_count = 0
    for word in words:
        add_len = len(word) + (1 if current else 0)
        if current and (char_count + add_len > 62 or len(current) >= 11):
            chunks.append(current)
            current, char_count = [], 0
            add_len = len(word)
        current.append(word)
        char_count += add_len
    if current:
        chunks.append(current)
    total_words = max(1, len(words))
    available = max(0.5, duration - 0.5)
    markup = ['<div class="caption-box" id="caption-box" aria-label="Caption simulasi, disalin persis dari Script Video Kode Etik.pdf">']
    cursor = 0
    serial = 0
    for group_index, chunk in enumerate(chunks, 1):
        group_duration = available * len(chunk) / total_words
        markup.append(
            f'<div class="caption-group" id="{prefix}-caption-{group_index:02d}" '
            f'data-caption-start="{0.25 + cursor:.3f}" data-caption-duration="{group_duration:.3f}">'
        )
        markup.append('<div class="caption-line">')
        for word_index, word in enumerate(chunk, 1):
            serial += 1
            encoded = escape(word)
            markup.append(
                f'<span class="caption-word" id="{prefix}-word-{serial:03d}" data-word="{encoded}">'
                f'<span class="word-ink">{encoded}</span></span>'
            )
        markup.append('</div></div>')
        cursor += group_duration
    markup.append('</div>')
    return "".join(markup)


def caption_css(bottom: str = "35%") -> str:
    return f"""
.caption-box{{position:absolute;z-index:8;left:5%;right:5%;bottom:{bottom};height:116px;min-height:116px;max-height:116px;display:flex;align-items:center;justify-content:center;padding:0;border:0;border-radius:0;background:transparent;color:#F8F3EA;opacity:0;overflow:visible;box-shadow:none}}
.caption-group{{position:absolute;inset:10px 20px;display:flex;align-items:center;justify-content:center;width:auto;opacity:0}}
.caption-line{{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;width:fit-content;max-width:100%;max-height:82px;overflow:hidden;padding:6px 16px;border:1px solid rgba(248,243,234,.32);border-radius:14px;background:rgba(53,30,42,.94);box-shadow:0 4px 14px rgba(20,12,18,.25);font:700 27px/1.18 'DM Sans',sans-serif;letter-spacing:-.015em}}
.caption-word{{display:inline-block;flex:0 0 auto;width:0;max-width:900px;margin:0 0 4px;overflow:hidden;white-space:nowrap;opacity:0}}
.word-ink{{display:inline-block;white-space:nowrap;transform-origin:50% 50%}}
"""


def caption_js(prefix: str, duration: float) -> str:
    return f"""
const captionGroups=Array.from(document.querySelectorAll('#caption-box .caption-group'));
tl.fromTo('#caption-box',{{opacity:0,y:18}},{{opacity:1,y:0,duration:.35,ease:'power3.out'}},.12);
captionGroups.forEach(group=>{{
  const start=Number(group.dataset.captionStart), duration=Number(group.dataset.captionDuration);
  const words=Array.from(group.querySelectorAll('.caption-word'));
  const widths=words.map(word=>Math.ceil(word.querySelector('.word-ink').getBoundingClientRect().width)+16);
  const step=duration/Math.max(words.length,1);
  tl.fromTo(group,{{opacity:0,y:9}},{{opacity:1,y:0,duration:.14,ease:'power2.out'}},start);
  words.forEach((word,index)=>{{
    const at=start+step*index, ink=word.querySelector('.word-ink');
    tl.to(word,{{width:widths[index],opacity:1,duration:Math.min(.16,step*.7),ease:'power2.out'}},at);
    tl.fromTo(ink,{{color:'#F2D98D',y:4,scale:1.04}},{{color:'#F8F3EA',y:0,scale:1,duration:.18,ease:'back.out(1.3)'}},at+.05);
  }});
  const end=start+duration;
  const fadeAt=Math.max(start,end-.12);
  tl.to(group,{{opacity:0,y:-6,duration:.12,ease:'power1.in'}},fadeAt)
    .set(group,{{visibility:'hidden'}},end);
}});
tl.to('#caption-box',{{opacity:0,duration:.15,ease:'power1.in'}},Math.max(.2,{duration:.2f}-.18));
"""


def composition_art(frame_svg: Path, comp_id: str, frame_code: str, voice: str, duration: int,
                    scene_kind: str, index: int, scene7_people_svg: Path | None = None) -> str:
    tree = ET.parse(frame_svg)
    source = tree.getroot()
    source_desc = next((child.text or "" for child in source if child.tag == svg_tag("desc")), "")
    art_children = []
    for child in list(source):
        if child.tag in {svg_tag("title"), svg_tag("desc"), svg_tag("metadata")}:
            continue
        art_children.append(deepcopy(child))
    scene06b_images = {
        "scene06b-speaker-open": "speaker-open.png",
        "scene06b-speaker-lower": "speaker-lower.png",
        "scene06b-listener-attentive": "listener-attentive.png",
        "scene06b-listener-nod": "listener-nod.png",
        "scene06b-reflector-chest": "reflector-chest.png",
        "scene06b-reflector-settle": "reflector-settle.png",
    }
    for child in art_children:
        for node in child.iter():
            if node.text and "../assets/" in node.text:
                node.text = node.text.replace("../assets/", "assets/fonts/")
            image_id = node.get("id")
            if scene_kind == "scene-06b" and image_id in scene06b_images:
                node.set("href", f"../assets/scene06b/{scene06b_images[image_id]}")
            if scene_kind == "scene-01" and node.tag == svg_tag("animate"):
                parent_map = {c: p for p in child.iter() for c in list(p)}
                parent = parent_map.get(node)
                if parent is not None:
                    parent.remove(node)

    artwork = ET.Element(svg_tag("svg"), {
        "width": "1080", "height": "1920", "viewBox": "0 0 1080 1920",
        "role": "img", "aria-label": source_desc, "data-format": "portrait-9x16",
    })
    camera = ET.SubElement(artwork, svg_tag("g"), {"id": "art-camera"})
    for child in art_children:
        if child.get("id") == "short-video-safe-composition" and scene_kind == "scene-07a":
            # Reuse the exact Scene 2B cloud, but let GSAP rather than SMIL control it.
            for node in child.iter():
                if node.tag == svg_tag("animate"):
                    parent = {c: p for p in child.iter() for c in list(p)}.get(node)
                    if parent is not None:
                        parent.remove(node)
                if node.get("id", "").startswith("word-cloud-tag-"):
                    node.set("opacity", "1")
            cloud = deepcopy(child)
            if scene7_people_svg:
                people_root = ET.parse(scene7_people_svg).getroot()
                target = next((node for node in people_root.iter() if node.get("id") == "scene07-people-reveal"), None)
                if target is not None:
                    parents = {c: p for p in people_root.iter() for c in list(p)}
                    ancestor = parents.get(target)
                    transform = []
                    while ancestor is not None and ancestor is not people_root:
                        if ancestor.get("transform"):
                            transform.append(ancestor.get("transform"))
                        ancestor = parents.get(ancestor)
                    reveal_wrap = ET.Element(svg_tag("g"), {"id": "people-reveal-layer", "opacity": "0"})
                    wrapper = ET.SubElement(reveal_wrap, svg_tag("g"))
                    if transform:
                        wrapper.set("transform", " ".join(reversed(transform)))
                    wrapper.append(deepcopy(target))
                    camera.append(reveal_wrap)
            camera.append(cloud)
        else:
            camera.append(child)
    ET.SubElement(artwork, svg_tag("rect"), {
        "id": "entry-wipe", "x": "0", "y": "0",
        # Scene 1 is already the first beat, so show the presenter at t=0. Other
        # compositions retain their wipe for transitions between storyboard beats.
        "width": "0" if scene_kind == "scene-01" else "1080", "height": "1920",
        "fill": "#351E2A" if scene_kind == "scene-01" else ("#F8F3EA" if index % 2 == 0 else "#351E2A"),
    })
    ET.indent(artwork, space="  ")
    artwork_html = ET.tostring(artwork, encoding="unicode")

    caption_bottom = {
        "scene-05a": "33.2%", "scene-05b": "33.2%",
        "scene-06a": "33.2%", "scene-06b": "33.2%", "scene-06c": "37%",
        "scene-07b": "48.2%",
    }.get(comp_id, "35%")
    extra_css = caption_css(caption_bottom)
    if comp_id in {"scene-06a", "scene-06b"}:
        extra_css += "\n#caption-box .caption-line{padding:4px 16px}\n"
    if comp_id == "scene-07b":
        extra_css += "\n#caption-box .caption-line{font-size:26px;line-height:1.08;padding:4px 14px}\n"
    if scene_kind == "scene-01":
        entry_camera_js = "tl.to(camera,{scale:1,x:0,y:0,duration:.7,ease:'power3.out',onUpdate:updateCamera},0);"
    else:
        entry_camera_js = """tl.fromTo('#art-camera',{opacity:0},{opacity:1,duration:.25,ease:'power1.out'},0)
  .to(camera,{scale:1,x:0,y:0,duration:.7,ease:'power3.out',onUpdate:updateCamera},.05)
  .fromTo('#entry-wipe',{attr:{width:1080}},{attr:{width:0},duration:.56,ease:'power3.inOut'},0);"""
    html = f'''<!doctype html><template>
<style>
@font-face{{font-family:'Space Grotesk';src:url('assets/fonts/SpaceGrotesk-Variable.ttf') format('truetype');font-weight:300 700}}
@font-face{{font-family:'DM Sans';src:url('assets/fonts/DMSans-Variable.ttf') format('truetype');font-weight:300 700}}
@font-face{{font-family:'IBM Plex Mono';src:url('assets/fonts/IBMPlexMono-Regular.ttf') format('truetype');font-weight:400}}
*{{box-sizing:border-box}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#F8F3EA}}
svg{{position:absolute;inset:0;display:block;width:100%;height:100%;overflow:hidden}}
{extra_css}
</style>
<div id="root" data-composition-id="{comp_id}" data-width="1080" data-height="1920">
{artwork_html}
{add_caption_markup(comp_id, voice, duration)}
</div>
<script>
window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true}});
const camera={{scale:1.025,x:0,y:18}};
const updateCamera=()=>{{const cx=540,cy=760;document.querySelector('#art-camera').setAttribute('transform',`translate(${{cx*(1-camera.scale)+camera.x}} ${{cy*(1-camera.scale)+camera.y}}) scale(${{camera.scale}})`);}};
updateCamera();
{entry_camera_js}
{scene_motion_js(comp_id, scene_kind, duration, index)}
{caption_js(comp_id, duration)}
window.__timelines['{comp_id}']=tl;
</script>
</template>
'''
    return html


def scene_motion_js(comp_id: str, scene_kind: str, duration: int, index: int) -> str:
    if scene_kind == "scene-01":
        return """const cards=['#public-comment-avoidant','#public-comment-toxic','#public-comment-depresi','#public-comment-narcissistic'];
          const cardStarts=[2.8,7.9,12.7,17.7];
          cards.forEach((card,i)=>tl.fromTo(card,{x:i%2===0?-34:34,y:16,scale:.965,opacity:0,transformOrigin:'50% 50%'},{x:0,y:0,scale:1,opacity:1,duration:.58,ease:'back.out(1.18)'},cardStarts[i]));
          tl.to('#spresenter-Character',{y:-3,duration:1.35,ease:'sine.inOut',yoyo:true,repeat:9},.75)
            .fromTo('#closing-onscreen-question',{y:20,scale:.96,opacity:0},{y:0,scale:1,opacity:1,duration:.55,ease:'back.out(1.16)'},22.5)
            .to('#closing-onscreen-question',{opacity:0,y:-9,duration:.32,ease:'power2.in'},26.4)
            .to(camera,{scale:1.14,x:-6,y:-12,duration:2.7,ease:'power2.inOut',onUpdate:updateCamera},27.0);"""
    if scene_kind == "scene-04a":
        return """tl.to(camera,{scale:1.075,x:-12,y:-28,duration:2.1,ease:'sine.inOut',onUpdate:updateCamera},2.0)
          .to('#scoworkers-character-2',{y:-3,duration:1.35,ease:'sine.inOut',yoyo:true,repeat:3},.35)
          .fromTo('#missed-target-card',{y:20,opacity:0},{y:0,opacity:1,duration:.55,ease:'back.out(1.3)'},.55)
          .fromTo('#raka-small-thought-cloud',{scale:.72,opacity:0},{scale:1,opacity:1,duration:.72,ease:'back.out(1.45)',transformOrigin:'82% 90%'},3.0)
          .to('#raka-small-thought-cloud',{y:-8,duration:1.1,ease:'sine.inOut',yoyo:true,repeat:1},6.5);"""
    if scene_kind == "scene-04b":
        return """tl.to(camera,{scale:1.05,x:8,y:-12,duration:1.25,ease:'power2.inOut',onUpdate:updateCamera},1.1)
          .to('#scoworkers-character-2',{x:-2.4,y:-2.1,duration:1.12,ease:'sine.inOut',yoyo:true,repeat:1},.25)
          .to('#scoworkers-character-1',{x:2.1,y:-2,duration:1.18,ease:'sine.inOut',yoyo:true,repeat:1},.48)
          .fromTo('#raka-quote',{x:-72,opacity:0,scale:.96},{x:0,opacity:1,scale:1,duration:.58,ease:'power3.out'},.35)
          .fromTo('#dina-quote',{x:72,opacity:0,scale:.96},{x:0,opacity:1,scale:1,duration:.6,ease:'power3.out'},1.55)
          .to('#raka-quote',{x:-4,duration:.22,ease:'sine.inOut',yoyo:true,repeat:1},3.1);"""
    if scene_kind == "scene-04b2":
        return """tl.to(camera,{scale:1.065,x:0,y:-16,duration:1.1,ease:'power2.out',onUpdate:updateCamera},.9)
          .to('#scoworkers-character-2',{y:-2.7,duration:1.1,ease:'sine.inOut',yoyo:true,repeat:1},.2)
          .to('#scoworkers-character-1',{y:-2.4,duration:1.15,ease:'sine.inOut',yoyo:true,repeat:1},.42)
          .fromTo('#narcissistic-stamp',{opacity:0,scale:.9},{opacity:1,scale:1,duration:.62,ease:'back.out(1.3)',transformOrigin:'50% 50%'},.45);"""
    if scene_kind == "scene-04c":
        return """tl.fromTo('#stigma-warning-post',{y:-55,scale:.94,opacity:0},{y:0,scale:1,opacity:1,duration:.64,ease:'back.out(1.25)'},.42)
          .to('#scoworkers-character-2',{y:-2.8,duration:1.18,ease:'sine.inOut',yoyo:true,repeat:3},.35)
          .fromTo('#notification-1',{x:130,y:-16,opacity:0},{x:0,y:0,opacity:1,duration:.48,ease:'back.out(1.35)'},2.7)
          .fromTo('#notification-2',{x:142,y:-16,opacity:0},{x:0,y:0,opacity:1,duration:.5,ease:'back.out(1.35)'},4.65)
          .fromTo('#notification-3',{x:154,y:-16,opacity:0},{x:0,y:0,opacity:1,duration:.52,ease:'back.out(1.35)'},6.6)
          .to(camera,{scale:1.04,x:6,y:-10,duration:2.2,ease:'sine.inOut',onUpdate:updateCamera},5.8);"""
    if scene_kind == "scene-04d":
        return """tl.fromTo('#unanswered-group-notifications',{x:60,opacity:0},{x:0,opacity:1,duration:.7,ease:'power2.out'},.3)
          .to('#scoworkers-character-1',{y:-2.7,duration:1.22,ease:'sine.inOut',yoyo:true,repeat:2},.55)
          .fromTo('#dina-empty-speech-bubble',{scale:.84,opacity:0},{scale:1,opacity:1,duration:.55,ease:'back.out(1.25)',transformOrigin:'70% 100%'},1.6)
          .fromTo('#final-onscreen-text',{y:32,scale:.92,opacity:0},{y:0,scale:1,opacity:1,duration:.6,ease:'back.out(1.2)'},4.2)
          .to(camera,{scale:1.015,x:0,y:-2,duration:2,ease:'sine.inOut',onUpdate:updateCamera},5.2);"""
    if scene_kind == "scene-05a":
        return """tl.to(camera,{scale:1.07,x:0,y:-20,duration:2.4,ease:'sine.inOut',onUpdate:updateCamera},.7)
          .fromTo('#ethics-book-cover',{y:55,rotation:1.2,opacity:0},{y:0,rotation:0,opacity:1,duration:.82,ease:'back.out(1.18)'},.25)
          .to('#ethics-book-cover',{y:-2.6,duration:1.45,ease:'sine.inOut',yoyo:true,repeat:1},1.25);"""
    if scene_kind == "scene-05b":
        return """tl.fromTo('#open-ethics-book',{scale:.92,opacity:0,y:42},{scale:1,opacity:1,y:0,duration:.72,ease:'power3.out',transformOrigin:'50% 50%'},.15)
          .to('#open-ethics-book',{y:-2.5,duration:2.6,ease:'sine.inOut',yoyo:true,repeat:6},1.0)
          .fromTo('#scene05-article-card-09',{x:-52,opacity:0},{x:0,opacity:1,duration:.58,ease:'power3.out'},3.5)
          .fromTo('#scene05-article-card-15',{x:-62,opacity:0},{x:0,opacity:1,duration:.58,ease:'power3.out'},10.8)
          .fromTo('#scene05-article-card-28',{x:62,opacity:0},{x:0,opacity:1,duration:.58,ease:'power3.out'},19.0)
          .fromTo('#scene05-article-card-31',{x:62,opacity:0},{x:0,opacity:1,duration:.58,ease:'power3.out'},28.2)
          .to(camera,{scale:1.035,x:0,y:-5,duration:4,ease:'sine.inOut',onUpdate:updateCamera},31.5);"""
    if scene_kind.startswith("scene-06"):
        step = {"scene-06a": 0, "scene-06b": 1, "scene-06c": 2}[scene_kind]
        life_motion = {
            "scene-06a": """.to('#sresearch-freepik--Character--inject-2',{y:-2.8,duration:1.15,ease:'sine.inOut',yoyo:true,repeat:3},.35)""",
            "scene-06b": """.to('#scene06b-speaker-open',{opacity:0,duration:.32,ease:'sine.inOut'},1.28)
              .to('#scene06b-speaker-lower',{opacity:1,duration:.32,ease:'sine.inOut'},1.28)
              .to('#scene06b-speaker-lower',{opacity:0,duration:.3,ease:'sine.inOut'},2.3)
              .to('#scene06b-speaker-open',{opacity:1,duration:.3,ease:'sine.inOut'},2.3)
              .to('#scene06b-listener-attentive',{opacity:0,duration:.24,ease:'sine.inOut'},3.05)
              .to('#scene06b-listener-nod',{opacity:1,duration:.24,ease:'sine.inOut'},3.05)
              .to('#scene06b-listener-nod',{opacity:0,duration:.24,ease:'sine.inOut'},3.82)
              .to('#scene06b-listener-attentive',{opacity:1,duration:.24,ease:'sine.inOut'},3.82)
              .to('#scene06b-listener-attentive',{opacity:0,duration:.22,ease:'sine.inOut'},6.12)
              .to('#scene06b-listener-nod',{opacity:1,duration:.22,ease:'sine.inOut'},6.12)
              .to('#scene06b-listener-nod',{opacity:0,duration:.24,ease:'sine.inOut'},6.82)
              .to('#scene06b-listener-attentive',{opacity:1,duration:.24,ease:'sine.inOut'},6.82)
              .to('#scene06b-reflector-chest',{opacity:0,duration:.32,ease:'sine.inOut'},6.62)
              .to('#scene06b-reflector-settle',{opacity:1,duration:.32,ease:'sine.inOut'},6.62)
              .to('#scene06b-reflector-settle',{opacity:0,duration:.32,ease:'sine.inOut'},7.54)
              .to('#scene06b-reflector-chest',{opacity:1,duration:.32,ease:'sine.inOut'},7.54)""",
            "scene-06c": """.to('#stodo-Character',{rotation:.35,svgOrigin:'158 410',duration:1.25,ease:'sine.inOut',yoyo:true,repeat:2},.38)
              .to('#stodo-to-do-list',{rotation:-1.1,svgOrigin:'314 131',duration:.48,ease:'power2.out'},.95)
              .to('#stodo-to-do-list',{rotation:.55,svgOrigin:'314 131',duration:.75,ease:'sine.inOut'},1.43)
              .to('#stodo-to-do-list',{rotation:0,svgOrigin:'314 131',duration:.52,ease:'power2.out'},2.18)
              .set('#scene06-clipboard-check-1, #scene06-clipboard-check-2, #scene06-clipboard-check-3, #scene06-clipboard-check-4',{attr:{'stroke-dashoffset':100,opacity:0}},0)
              .to(['#stodo-pointing-arm-upper','#stodo-pointing-arm-hand'],{rotation:-3,svgOrigin:'181.63 157.85',duration:.2,ease:'power2.in'},2.5)
              .to(['#stodo-pointing-arm-upper','#stodo-pointing-arm-hand'],{rotation:-1.5,svgOrigin:'181.63 157.85',duration:.18,ease:'power2.out'},2.7)
              .to('#stodo-pointing-arm-hand-aim',{rotation:-3,transformOrigin:'50% 50%',transformBox:'fill-box',duration:.2,ease:'power2.out'},2.5)
              .to('#scene06-clipboard-check-1',{attr:{'stroke-dashoffset':0,opacity:1},duration:.38,ease:'power2.out'},2.75)
              .to(['#stodo-pointing-arm-upper','#stodo-pointing-arm-hand'],{rotation:1,svgOrigin:'181.63 157.85',duration:.18,ease:'power2.out'},3.31)
              .to('#stodo-pointing-arm-hand-aim',{rotation:14,transformOrigin:'50% 50%',transformBox:'fill-box',duration:.18,ease:'power2.out'},3.31)
              .to('#scene06-clipboard-check-2',{attr:{'stroke-dashoffset':0,opacity:1},duration:.38,ease:'power2.out'},3.37)
              .to(['#stodo-pointing-arm-upper','#stodo-pointing-arm-hand'],{rotation:3.5,svgOrigin:'181.63 157.85',duration:.18,ease:'power2.out'},3.93)
              .to('#stodo-pointing-arm-hand-aim',{rotation:28,transformOrigin:'50% 50%',transformBox:'fill-box',duration:.18,ease:'power2.out'},3.93)
              .to('#scene06-clipboard-check-3',{attr:{'stroke-dashoffset':0,opacity:1},duration:.38,ease:'power2.out'},3.99)
              .to(['#stodo-pointing-arm-upper','#stodo-pointing-arm-hand'],{rotation:6,svgOrigin:'181.63 157.85',duration:.18,ease:'power2.out'},4.55)
              .to('#stodo-pointing-arm-hand-aim',{rotation:42,transformOrigin:'50% 50%',transformBox:'fill-box',duration:.18,ease:'power2.out'},4.55)
              .to('#scene06-clipboard-check-4',{attr:{'stroke-dashoffset':0,opacity:1},duration:.38,ease:'power2.out'},4.61)
              .to('#stodo-pointing-arm-hand-aim',{rotation:0,transformOrigin:'50% 50%',transformBox:'fill-box',duration:.28,ease:'power2.out'},5.05)
              .to(['#stodo-pointing-arm-upper','#stodo-pointing-arm-hand'],{rotation:0,svgOrigin:'181.63 157.85',duration:.28,ease:'power2.out'},5.05)
              .fromTo('#scene06-checkpoint-text-06C',{x:16,opacity:0},{x:0,opacity:1,duration:.52,ease:'power3.out'},5.25)
              .fromTo('#scene06-check-tick-06C',{attr:{'stroke-dashoffset':58,opacity:0},scale:.75,transformOrigin:'50% 50%'},{attr:{'stroke-dashoffset':0,opacity:1},scale:1,duration:.62,ease:'back.out(1.2)'},7.25)
              .to('#sfeelingblue-freepik--Character--inject-2',{rotation:-.5,transformOrigin:'50% 92%',transformBox:'fill-box',duration:.9,ease:'sine.inOut',yoyo:true,repeat:2},7.6)
              .to('#sfeelingblue-freepik--Character--inject-2',{y:-2.2,duration:.52,ease:'sine.inOut',yoyo:true,repeat:1},7.8)""",
        }[scene_kind]
        return f"""tl.to(camera,{{scale:1.035,x:0,y:-10,duration:1.2,ease:'power2.out',onUpdate:updateCamera}},.5)
          .fromTo('#scene06-step-{['06A','06B','06C'][step]}',{{y:34,opacity:0}},{{y:0,opacity:1,duration:.58,ease:'back.out(1.25)'}},.22)
          {life_motion}
          .fromTo('#normal-emotions-coda',{{y:34,opacity:0}},{{y:0,opacity:1,duration:.6,ease:'back.out(1.2)'}},7.7);"""
    if scene_kind == "scene-07a":
        return """const tags=Array.from(document.querySelectorAll('[id^=word-cloud-tag-]'));
          tl.to(tags,{opacity:0,scale:.72,rotation:0,transformOrigin:'50% 50%',duration:.78,ease:'power3.in',stagger:{each:.045,from:'center'}},1.35)
            .fromTo('#people-reveal-layer',{opacity:0,scale:.78,transformOrigin:'50% 50%'},{opacity:1,scale:1,duration:1.05,ease:'power3.out'},3.85)
            .to('#ssocial-freepik--character-1--inject-2',{y:-2.35,duration:.52,ease:'sine.inOut',yoyo:true,repeat:1},4.2)
            .to('#ssocial-freepik--character-2--inject-2',{y:-2.7,duration:.55,ease:'sine.inOut',yoyo:true,repeat:1},4.35)
            .to('#ssocial-freepik--character-3--inject-2',{y:-2.1,duration:.5,ease:'sine.inOut',yoyo:true,repeat:1},4.5)
            .to(camera,{scale:1.065,x:0,y:-34,duration:1.15,ease:'power2.inOut',onUpdate:updateCamera},4.3)
            .to(camera,{scale:1,x:0,y:0,duration:1.1,ease:'power2.inOut',onUpdate:updateCamera},5.4);"""
    if scene_kind == "scene-07b":
        return """tl.fromTo('#scene07-people-reveal',{opacity:0,y:22},{opacity:1,y:0,duration:.7,ease:'power3.out'},.2)
          .to('#ssocial-freepik--character-1--inject-2',{y:-2.35,duration:.6,ease:'sine.inOut',yoyo:true,repeat:2},.6)
          .to('#ssocial-freepik--character-2--inject-2',{y:-2.7,duration:.64,ease:'sine.inOut',yoyo:true,repeat:2},.72)
          .to('#ssocial-freepik--character-3--inject-2',{y:-2.1,duration:.58,ease:'sine.inOut',yoyo:true,repeat:2},.84)
          .fromTo('#final-onscreen-text',{scale:.88,opacity:0,y:30},{scale:1,opacity:1,y:0,duration:.55,ease:'back.out(1.3)'},.9)
          .to(camera,{scale:1.01,x:0,y:0,duration:1.6,ease:'sine.inOut',onUpdate:updateCamera},1.6);"""
    return ""


def audio_track(track_id: str, src: str, start: float, duration: float, volume: float,
                track_index: int, fades: bool = False) -> str:
    attrs = [
        f'id="{track_id}"', 'class="clip"', f'src="{src}"',
        f'data-start="{start:.3f}"', f'data-duration="{duration:.3f}"',
        f'data-track-index="{track_index}"', f'data-volume="{volume}"',
    ]
    if fades:
        attrs += ['data-fade-in="0.8"', 'data-fade-out="1.0"']
    return '<audio ' + ' '.join(attrs) + '></audio>'


def make_project(scene_number: int, project_id: str, label: str, frames: list[dict], total: int,
                 starts: list[float], kind_prefix: str) -> Path:
    folder = PROJECTS / project_id
    comp_dir = folder / "compositions"
    comp_dir.mkdir(parents=True, exist_ok=True)
    copy_project_assets(folder)
    beats = []
    clip_nodes = []
    offsets = []
    for index, (frame, start) in enumerate(zip(frames, starts)):
        suffix = frame["code"].lower()[1:] if frame["code"].startswith("4") else frame["code"].lower()[2:]
        comp_id = f"scene-{scene_number:02d}{suffix}"
        slug = frame["slug"]
        source_svg = ROOT / "scenes" / f"scene-{slug}.svg"
        duration = duration_from_frame(frame)
        kind = comp_id
        reveal_svg = ROOT / "scenes" / f"scene-07b-think-before-you-label.svg" if kind == "scene-07a" else None
        frame_voice = board.SCENES[0]["voice"] if scene_number == 1 else frame.get("voice", "")
        html = composition_art(source_svg, comp_id, frame["code"], frame_voice, duration,
                               kind, index, reveal_svg)
        (comp_dir / f"{comp_id}.html").write_text(html, encoding="utf-8")
        # A short overlap allows the entering composition's motivated wipe to reveal over its predecessor.
        clip_duration = min(duration + (0.42 if index < len(frames) - 1 else 0), total - start)
        clip_nodes.append(
            f'<div id="{comp_id}" class="clip" data-composition-id="{comp_id}" '
            f'data-composition-src="compositions/{comp_id}.html" data-start="{start:.2f}" '
            f'data-duration="{clip_duration:.2f}" data-track-index="0" data-track-kind="graphics" '
            f'data-width="1080" data-height="1920"></div>'
        )
        beats.append({"code": frame["code"], "title": frame["title"], "time": frame["time"], "start": start})
        offsets.append(start)

    tracks = [audio_track(f"{project_id}-music", MUSIC, 0, total, .072, 2, True)]
    if scene_number == 4:
        for cue_id, when, src, volume in [
            ("self-label", 4.9, SFX["soft"], .12),
            ("conflict", 12.4, SFX["impact"], .12),
            ("stamp", 18.2, SFX["impact2"], .18),
            ("post", 25.1, SFX["pop"], .16),
            ("isolation", 33.2, SFX["soft"], .13),
        ]:
            duration = {SFX["soft"]: .191, SFX["impact"]: .183, SFX["impact2"]: .147, SFX["pop"]: .110}[src]
            tracks.append(audio_track(f"{project_id}-sfx-{cue_id}", src, when, duration, volume, 1))
    elif scene_number == 5:
        tracks += [
            audio_track(f"{project_id}-sfx-cover", SFX["impact"], 0.55, .183, .12, 1),
            audio_track(f"{project_id}-sfx-page", SFX["soft"], 6.4, .191, .13, 1),
            audio_track(f"{project_id}-sfx-page-end", SFX["impact2"], 41.8, .147, .13, 1),
        ]
    elif scene_number == 6:
        for index, when in enumerate((.5, 10.5, 20.5), 1):
            cue = SFX["pop"] if index < 3 else SFX["impact2"]
            cue_duration = .110 if cue == SFX["pop"] else .147
            tracks.append(audio_track(f"{project_id}-sfx-step-{index}", cue, when, cue_duration, .14, 1))
    elif scene_number == 7:
        tracks += [
            audio_track(f"{project_id}-sfx-cloud", SFX["storm"], 0.7, 4.7, .12, 1),
            audio_track(f"{project_id}-sfx-reveal", SFX["impact"], 4.6, .183, .12, 1),
            audio_track(f"{project_id}-sfx-end-text", SFX["soft"], 7.05, .191, .15, 1),
        ]
    meta = {"id": project_id, "name": f"Therapy Speak Gone Wrong · Scene {scene_number}", "width": 1080, "height": 1920, "fps": 30}
    (folder / "meta.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
    (folder / "hyperframes.json").write_text(json.dumps({"$schema": "https://hyperframes.heygen.com/schema/hyperframes.json", "registry": "https://raw.githubusercontent.com/heygen-com/hyperframes/main/registry", "paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"}}, indent=2) + "\n", encoding="utf-8")
    (folder / "package.json").write_text(json.dumps({"name": f"therapy-speak-{project_id}", "private": True, "type": "module", "scripts": {"check": "npx --yes hyperframes@0.9.106 check"}}, indent=2) + "\n", encoding="utf-8")
    (folder / "README.md").write_text(
        f"# Scene {scene_number} motion study\n\n{label}. The compositions reuse the existing storyboard SVGs and licensed Storyset source art. Captions reproduce the PDF voice-over word for word and use estimated pacing; they are not derived from a voice recording.\n",
        encoding="utf-8",
    )
    project_title = f"Therapy Speak Gone Wrong · Scene {scene_number}"
    html = f'''<!doctype html><html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=1080,height=1920,initial-scale=1"><title>{project_title}</title><script src="https://cdn.jsdelivr.net/npm/gsap@3.15.1/dist/gsap.min.js"></script><style>*{{box-sizing:border-box}}html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#F8F3EA}}#root{{position:relative;width:100%;height:100%;overflow:hidden;background:#F8F3EA}}.clip{{position:absolute;inset:0;width:100%;height:100%;overflow:hidden}}</style></head><body><div id="root" data-composition-id="{project_id}-motion" data-start="0" data-duration="{total}" data-width="1080" data-height="1920">{''.join(clip_nodes)}{''.join(tracks)}</div><script>window.__timelines=window.__timelines||{{}};window.__timelines['{project_id}-motion']=gsap.timeline({{paused:true}});</script></body></html>'''
    (folder / "index.html").write_text(html, encoding="utf-8")
    (folder / "transcript.json").write_text(json.dumps({"language": "id-en", "captions": [{"code": f["code"], "text": board.SCENES[0]["voice"] if scene_number == 1 else f.get("voice", ""), "estimatedStart": starts[i], "duration": duration_from_frame(f)} for i, f in enumerate(frames)]}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return folder


def add_scene2_captions() -> None:
    ids = ["scene-02a", "scene-02b", "scene-02c"]
    starts = [0, 15, 25]
    durations = [15, 10, 10]
    for comp_id, voice, duration in zip(ids, SCENE2_VO, durations):
        path = PROJECTS / "compositions" / f"{comp_id}.html"
        original = path.read_text(encoding="utf-8")
        if 'id="caption-box"' in original:
            start = original.find('<div class="caption-box"')
            pos = start
            depth = 0
            while pos < len(original):
                next_open = original.find("<div", pos)
                next_close = original.find("</div>", pos)
                if next_close < 0:
                    raise RuntimeError(f"Unclosed caption markup in {path}")
                if next_open >= 0 and next_open < next_close:
                    depth += 1
                    pos = next_open + 4
                else:
                    depth -= 1
                    pos = next_close + 6
                    if depth == 0:
                        original = original[:start] + original[pos:]
                        break
            injection_start = original.find("const captionGroups=")
            timeline_marker = f'  window.__timelines["{comp_id}"] = tl;'
            injection_end = original.find(timeline_marker, injection_start)
            if injection_start >= 0 and injection_end >= 0:
                original = original[:injection_start].rstrip() + "\n" + original[injection_end:]
        css_end = "svg{display:block;width:100%;height:100%;overflow:hidden}"
        if css_end in original:
            extra_css = ""
            if ".caption-box" not in original:
                extra_css += caption_css("35%")
            if comp_id == "scene-02a" and "#caption-box{left:4%;right:48%}" not in original:
                # Keep this caption in the open lower-left band, below the comment card
                # and clear of the seated person on the right throughout the camera move.
                extra_css += "\n#caption-box{left:4%;right:48%}\n"
            if extra_css:
                original = original.replace(css_end, css_end + extra_css)
        root_end = "</svg>\n\n</div>\n<script>"
        if root_end not in original:
            root_end = "</svg>\n</div>\n<script>"
        markup = add_caption_markup(comp_id, voice, duration)
        if comp_id == "scene-02b":
            # The Scene 2B word cloud is intentionally full-frame; its persistent
            # lower-third caption is allowed to cover only this composition's tags.
            markup = markup.replace(
                'id="caption-box"',
                'id="caption-box" data-layout-allow-occlusion="true"',
                1,
            )
        if root_end in original:
            original = original.replace(root_end, "</svg>\n" + markup + "\n</div>\n<script>", 1)
        else:
            raise RuntimeError(f"Cannot insert caption overlay in {path}")
        injection = caption_js(comp_id, duration)
        timeline_marker = f'  window.__timelines["{comp_id}"] = tl;'
        if timeline_marker in original:
            original = original.replace(timeline_marker, injection + "\n" + timeline_marker, 1)
        path.write_text(original, encoding="utf-8")


def copy_project_assets(folder: Path) -> None:
    sources = PROJECTS / "assets"
    for relative in [
        "fonts/SpaceGrotesk-Variable.ttf", "fonts/SpaceGrotesk-OFL.txt",
        "fonts/DMSans-Variable.ttf", "fonts/DMSans-OFL.txt",
        "fonts/IBMPlexMono-Regular.ttf", "fonts/IBMPlexMono-OFL.txt",
        "music/cylinder-five-chris-zabriskie.ogg",
        "sfx/interface/drop_001.ogg", "sfx/interface/drop_002.ogg",
        "sfx/impact/impactSoft_medium_001.ogg", "sfx/impact/impactSoft_medium_004.ogg",
        "sfx/atmosphere/storm-01-building-rumble.ogg",
    ]:
        destination = folder / "assets" / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(sources / relative, destination)


def main() -> None:
    add_scene2_captions()
    frames1 = board.SCENES[0]["frames"]
    frames4 = board.SCENES[3]["frames"]
    frames5 = board.SCENES[4]["frames"]
    frames6 = board.SCENES[5]["frames"]
    frames7 = board.SCENES[6]["frames"]
    make_project(1, "scene-01", "One continuous presenter scene with four staggered public-comment entrances, subtle presenter idle motion, and a final push into her tablet.", frames1, 30, [0], "scene-01")
    make_project(4, "scene-04", "Five linked Raka and Dina story beats with motivated camera pushes, match cuts, and verbatim simulated captions.", frames4, 40, [0, 12, 17, 22, 32], "scene-04")
    make_project(5, "scene-05", "A code-of-ethics book cover opens into the four principles as the script names them.", frames5, 45, [0, 6], "scene-05")
    make_project(6, "scene-06", "Three full-frame checklist actions, one source illustration and one VO caption track per step.", frames6, 30, [0, 10, 20], "scene-06")
    make_project(7, "scene-07", "The Scene 2 hashtag cloud thins into human faces and bodies, then the closing headline lands.", frames7, 10, [0, 6], "scene-07")
    print("Built Scene 1 and Scenes 4–7 HyperFrames projects plus VO captions for Scenes 2 and 4–7.")


if __name__ == "__main__":
    main()
