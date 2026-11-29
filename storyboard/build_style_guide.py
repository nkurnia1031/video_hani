#!/usr/bin/env python3
"""Build the replacement Cherry Cola Editorial palette and scene-style guide."""
from pathlib import Path
import os
import subprocess

from docx import Document
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parent
OUT_DOCX = ROOT / "Cherry_Cola_Editorial_Style_Guide.docx"
OUT_PDF = ROOT / "Cherry_Cola_Editorial_Style_Guide.pdf"
COLORS = {
    "Black Cherry": ("#351E2A", "Identitas, latar utama, teks utama"),
    "Cherry Red": ("#A83F55", "Label keliru, konflik, peringatan"),
    "Butter Yellow": ("#F2D98D", "Insight dan aksen perhatian"),
    "Powder Blue": ("#C7DCE8", "Ketenangan, UI, penanda koreksi"),
    "Warm Cream": ("#F8F3EA", "Kartu, halaman baca, kontras terang"),
    "Muted Sage": ("#A8B5A0", "Pemahaman, refleksi, solusi"),
}


def set_cell_fill(cell, color):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), color.lstrip("#"))
    tc_pr.append(shd)


def set_cell_margins(cell, top=100, start=120, bottom=100, end=120):
    tc = cell._tc
    tc_pr = tc.get_or_add_tcPr()
    margins = tc_pr.first_child_found_in("w:tcMar")
    if margins is None:
        margins = OxmlElement("w:tcMar")
        tc_pr.append(margins)
    for side, value in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = margins.find(qn(f"w:{side}"))
        if node is None:
            node = OxmlElement(f"w:{side}")
            margins.append(node)
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")


def style_run(run, family="DM Sans", size=10, color="#351E2A", bold=False):
    run.font.name = family
    run._element.rPr.rFonts.set(qn("w:eastAsia"), family)
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = RGBColor.from_string(color.lstrip("#"))


def add_text(cell, value, family="DM Sans", size=9, color="#351E2A", bold=False):
    cell.text = ""
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run(value)
    style_run(r, family, size, color, bold)
    set_cell_margins(cell)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    return p


def add_heading(doc, text, size=18, color="#351E2A"):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run(text)
    style_run(r, "Space Grotesk", size, color, True)
    return p


def main():
    doc = Document()
    section = doc.sections[0]
    section.page_width = Inches(8.27)
    section.page_height = Inches(11.69)
    section.top_margin = Inches(0.55)
    section.bottom_margin = Inches(0.55)
    section.left_margin = Inches(0.58)
    section.right_margin = Inches(0.58)

    title = doc.add_paragraph()
    title.paragraph_format.space_after = Pt(2)
    r = title.add_run("CHERRY COLA EDITORIAL")
    style_run(r, "Space Grotesk", 28, "#351E2A", True)
    subtitle = doc.add_paragraph()
    subtitle.paragraph_format.space_after = Pt(9)
    r = subtitle.add_run("THERAPY SPEAK GONE WRONG  ·  VISUAL STYLE GUIDE")
    style_run(r, "IBM Plex Mono", 9, "#A83F55", True)
    note = doc.add_paragraph()
    note.paragraph_format.space_after = Pt(10)
    r = note.add_run("Panduan ini menggantikan Opsi_B_Color_Palette_Per_Scene.pdf sebagai acuan warna, tipografi, dan gaya visual storyboard. Format video tetap portrait 9:16; Script Video Kode Etik.pdf tetap menjadi acuan utama isi dan VO.")
    style_run(r, "DM Sans", 10, "#351E2A")

    add_heading(doc, "01  ·  COLOR SYSTEM", 16)
    table = doc.add_table(rows=0, cols=4)
    table.autofit = False
    widths = [0.62, 1.45, 1.15, 4.0]
    for row in table.rows:
        for cell, width in zip(row.cells, widths):
            cell.width = Inches(width)
    for name, (hex_value, role) in COLORS.items():
        cells = table.add_row().cells
        cells[0].width = Inches(widths[0])
        set_cell_fill(cells[0], hex_value)
        add_text(cells[0], " ", size=9, color=hex_value)
        add_text(cells[1], name, "Space Grotesk", 9, "#351E2A", True)
        add_text(cells[2], hex_value, "IBM Plex Mono", 8.5, "#351E2A")
        add_text(cells[3], role, "DM Sans", 9, "#351E2A")

    add_heading(doc, "02  ·  TYPE SYSTEM", 16)
    fonts = doc.add_table(rows=0, cols=3)
    fonts.autofit = False
    font_rows = [
        ("Space Grotesk", "Headline, scene headline, dominant hashtag", "300–700"),
        ("DM Sans", "Body text, comments, dialogue, medium hashtag", "300–700"),
        ("IBM Plex Mono", "Small labels, article numbers, micro hashtag", "400"),
    ]
    for name, role, weight in font_rows:
        cells = fonts.add_row().cells
        cells[0].width, cells[1].width, cells[2].width = Inches(1.75), Inches(4.3), Inches(1.1)
        add_text(cells[0], name, "Space Grotesk", 9, "#351E2A", True)
        add_text(cells[1], role, "DM Sans", 9, "#351E2A")
        add_text(cells[2], weight, "IBM Plex Mono", 8, "#A83F55")

    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    r = p.add_run("COLOR MEANING  ")
    style_run(r, "IBM Plex Mono", 8, "#A83F55", True)
    r = p.add_run("Cherry Red = incorrect label / conflict  ·  Muted Sage = understanding / correction  ·  Butter Yellow = insight")
    style_run(r, "DM Sans", 9, "#351E2A")

    doc.add_page_break()
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("SCENE RECIPES")
    style_run(r, "Space Grotesk", 25, "#351E2A", True)
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(12)
    r = p.add_run("Gunakan peran warna dan tipografi secara konsisten. Ilustrasi karakter berasal dari SVG berlisensi terbuka; jangan menggambar atau menghasilkan karakter baru.")
    style_run(r, "DM Sans", 10, "#351E2A")

    recipes = [
        ("01 · THE HOOK", "Black Cherry; Warm Cream comment cards; Butter Yellow emphasis; Cherry Red misused terms.", "Space Grotesk headline, DM Sans comments. Presenter placeholder and four generic comment crops."),
        ("02 · WHAT IS THERAPY SPEAK?", "Warm Cream room; Black Cherry phone. 02B cloud uses Black Cherry, cream text, Cherry Red script terms, limited Yellow / Blue accents.", "Space Grotesk hero hashtags, DM Sans medium tags, IBM Plex Mono micro tags. Keep cloud dense and chaotic."),
        ("03 · WHEN LABELS GO WRONG", "Powder Blue case fields; Warm Cream panels; Cherry Red mistaken labels; Muted Sage corrections; Butter Yellow insight.", "One existing Storyset illustration per independent case. Keep the three cases separate."),
        ("04 · THE IMPACT", "Warm Cream scene; Powder Blue Raka; Muted Sage Dina; Cherry Red labels / conflict; Butter Yellow emphasis.", "One continuous Raka–Dina story across the five script beats. Never present a diagnosis as fact."),
        ("05 · ETHICAL PERSPECTIVE", "Black Cherry outside the Warm Cream digital page; Cherry Red article markers; Powder Blue page details; Butter Yellow highlights.", "Online Document · Rafiki plus four editable article cards and simple vector icons."),
        ("06 · WHAT TO DO INSTEAD", "Butter Yellow field; Warm Cream cards; Cherry Red step numbers; Powder Blue art panels; Muted Sage support labels.", "Three exact checklist lines, each paired with an existing Storyset illustration."),
        ("07 · CLOSING", "Black Cherry field; Warm Cream title; Powder Blue THINK; Butter Yellow LABEL; Muted Sage responsible-use line.", "Existing Feeling Blue and Social Interaction illustrations; title and editable creator identity slot."),
    ]
    cards = doc.add_table(rows=0, cols=2)
    cards.autofit = False
    recipes += [("PRODUCTION FORMAT", "Portrait 9:16 (1080 × 1920). Keep only on-screen artwork in scene frames; board labels, timecodes, and credits stay outside the frame.", "Color discipline: let one background lead. Reserve Cherry Red for misused labels / conflict and Muted Sage for correction / reflection.")]
    for index in range(0, len(recipes), 2):
        cells = cards.add_row().cells
        for offset in range(2):
            recipe = recipes[index + offset]
            cell = cells[offset]
            cell.width = Inches(3.57)
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.TOP
            set_cell_fill(cell, "#F8F3EA" if index < 6 else "#C7DCE8")
            set_cell_margins(cell, 150, 150, 150, 150)
            cell.text = ""
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(4)
            r = p.add_run(recipe[0])
            style_run(r, "IBM Plex Mono", 8, "#A83F55", True)
            for item, size in ((recipe[1], 8.5), (recipe[2], 8.5)):
                p = cell.add_paragraph()
                p.paragraph_format.space_after = Pt(4)
                r = p.add_run(item)
                style_run(r, "DM Sans", size, "#351E2A")

    footer = section.footer.paragraphs[0]
    footer.alignment = 2
    rr = footer.add_run("CHERRY COLA EDITORIAL  ·  REPLACES Opsi B COLOR DIRECTION  ·  SCRIPT REMAINS AUTHORITATIVE")
    style_run(rr, "IBM Plex Mono", 7, "#A83F55", True)

    doc.save(OUT_DOCX)
    profile = os.environ.copy()
    profile.setdefault("FONTCONFIG_FILE", "/tmp/cherry-fontconfig/fonts.conf")
    subprocess.run([
        "libreoffice", "-env:UserInstallation=file:///tmp/lo-cherry-style-guide",
        "--headless", "--convert-to", "pdf", "--outdir", str(ROOT), str(OUT_DOCX)
    ], check=True, env=profile, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    print(OUT_DOCX)
    print(OUT_PDF)


if __name__ == "__main__":
    main()
