# -*- coding: utf-8 -*-
"""Genera la presentacion PPTX a partir de docs/presentacion/guion.md.

- Dibuja el grafo del cerebro (datos de demo/grafo-cerebro.html) como fondo
  de portada usando matplotlib.
- Crea la presentacion con las notas del orador (discurso) por diapositiva.
"""

import json
import math
import os
import random
import re
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

BASE = os.path.dirname(os.path.abspath(__file__))
GUION = os.path.join(BASE, "guion.md")
GRAFO_HTML = os.path.abspath(os.path.join(BASE, "..", "..", "demo", "grafo-cerebro.html"))
IMG_GRAFO = os.path.join(BASE, "grafo-fondo.png")
OUT_PPTX = os.path.join(BASE, "Presentacion-Cerebros-Digitales.pptx")

COLOR_FONDO = RGBColor(0x10, 0x14, 0x1C)
COLOR_ACENTO = RGBColor(0x3C, 0xB4, 0x4B)
COLOR_ACENTO_ALT = RGBColor(0x43, 0x63, 0xD8)
COLOR_TITULO = RGBColor(0xFF, 0xFF, 0xFF)
COLOR_TEXTO = RGBColor(0xDF, 0xE6, 0xF2)
COLOR_SUBTEXTO = RGBColor(0x9A, 0xA7, 0xC0)

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)

FONTS = {
    "title": Pt(34),
    "slide_title": Pt(28),
    "bullet": Pt(16),
    "subbullet": Pt(14),
    "small": Pt(13),
    "portada_sub": Pt(20),
}


def parse_guion(path):
    text = open(path, encoding="utf-8").read()
    blocks = re.split(r"^## ", text, flags=re.M)
    slides = []
    for b in blocks:
        m = re.match(r"Diapositiva (\d+) — (.+)", b)
        if not m:
            continue
        num = int(m.group(1))
        titulo = m.group(2).strip()
        body = b[m.end():]
        fields = {}
        parts = re.split(r"\n\*\*", body)
        fields["_intro"] = parts[0].strip()
        for p in parts[1:]:
            key, _, val = p.partition("**:")
            fields[key.strip()] = val.strip().strip('"').strip()
        slides.append({"num": num, "titulo": titulo, **fields})
    slides.sort(key=lambda s: s["num"])
    return slides


def split_content(text):
    """Convierte el contenido del guion en bullets (b1) y sub-bullets (b2)."""
    lines = [ln.rstrip() for ln in text.splitlines()]
    bullets = []
    pending = []
    for ln in lines:
        if not ln.strip():
            if pending:
                bullets.append(("p", " ".join(pending)))
                pending = []
            continue
        if ln.startswith("- "):
            if pending:
                bullets.append(("p", " ".join(pending)))
                pending = []
            m = re.match(r"- \*\*(.+?)\*\*:\s*(.*)", ln)
            if m:
                bullets.append(("b1", m.group(1).strip() + (": " + m.group(2).strip() if m.group(2) else "")))
            else:
                bullets.append(("b1", ln[2:].strip()))
        elif ln.startswith("  - "):
            bullets.append(("b2", ln[4:].strip()))
        elif re.match(r"^\*\*.+\*\*:\s*$", ln):
            if pending:
                bullets.append(("p", " ".join(pending)))
                pending = []
            bullets.append(("b1", ln.strip().strip(":")))
        elif ln.startswith("**") and "**" in ln[2:]:
            if pending:
                bullets.append(("p", " ".join(pending)))
                pending = []
            key, _, rest = ln.partition("**:")
            bullets.append(("b1", key.strip() + (rest.strip() if rest.strip() else "")))
        else:
            pending.append(ln)
    if pending:
        bullets.append(("p", " ".join(pending)))
    return bullets


def load_graph_data():
    html = open(GRAFO_HTML, encoding="utf-8").read()
    m = re.search(r"const DATA = (\{.*?\});", html, re.S)
    return json.loads(m.group(1))


def draw_graph_image(data):
    random.seed(7)
    repos = data["repos"]
    center_repo = "Conocimiento"
    positions = {}
    n = len(repos)
    for i, repo in enumerate(repos):
        base_angle = (i * 2 * math.pi / n) + math.pi / 2
        cx = math.cos(base_angle) * 0.52
        cy = math.sin(base_angle) * 0.52
        radius = 0.15 if repo != center_repo else 0.05
        for node in data["nodes"]:
            if node["repo"] != repo:
                continue
            ang = random.uniform(0, 2 * math.pi)
            dist = radius * math.sqrt(random.uniform(0.35, 1.0))
            positions[node["id"]] = (cx + dist * math.cos(ang), cy + dist * math.sin(ang))

    fig, ax = plt.subplots(figsize=(16, 9), dpi=160)
    fig.patch.set_facecolor("#0b0e14")
    ax.set_facecolor("#0b0e14")
    ax.set_xlim(-1.25, 1.25)
    ax.set_ylim(-1.25, 1.25)
    ax.axis("off")

    for e in data["edges"]:
        if e["source"] not in positions or e["target"] not in positions:
            continue
        x = [positions[e["source"]][0], positions[e["target"]][0]]
        y = [positions[e["source"]][1], positions[e["target"]][1]]
        ax.plot(x, y, color="#556080", alpha=0.35, linewidth=0.6, zorder=1)

    for node in data["nodes"]:
        if node["id"] not in positions:
            continue
        x, y = positions[node["id"]]
        color = data["repoColors"].get(node["repo"], "#888888")
        size = 90 if node["label"] == "_index" else 45
        alpha = 1.0 if node["label"] == "_index" else 0.9
        ax.scatter(x, y, s=size, c=color, edgecolors="white", linewidths=0.5,
                   alpha=alpha, zorder=2)
        label = node["repo"].split("_")[-1] if node["label"] == "_index" else ""
        if node["label"] != "_index":
            label = node["label"]
        ax.annotate(label, (x, y), fontsize=4.5, color="#dfe6f2", alpha=0.8,
                    textcoords="offset points", xytext=(3, 3), zorder=3)

    fig.savefig(IMG_GRAFO, dpi=160, bbox_inches="tight", facecolor=fig.get_facecolor())
    plt.close(fig)


def add_background(slide, color=COLOR_FONDO):
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = color


def set_notes(slide, text):
    ns = slide.notes_slide
    tf = ns.notes_text_frame
    tf.text = text


def add_textbox(slide, left, top, width, height, anchor=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    return tf


def set_para(p, text, size, color, bold=False, align=PP_ALIGN.LEFT, space_after=6):
    p.text = text
    p.alignment = align
    p.space_after = Pt(space_after)
    run = p.runs[0]
    run.font.size = size
    run.font.color.rgb = color
    run.font.bold = bold
    run.font.name = "Segoe UI"


def add_overline(tf, text, color=COLOR_ACENTO):
    p = tf.paragraphs[0]
    set_para(p, text, FONTS["small"], color, bold=True, space_after=2)


def add_title(tf, text):
    p = tf.add_paragraph()
    set_para(p, text, FONTS["slide_title"], COLOR_TITULO, bold=True, space_after=10)


def add_bullets(tf, bullets, first_para=False):
    started = False
    for kind, text in bullets:
        if not started:
            p = tf.paragraphs[0]
            started = True
        else:
            p = tf.add_paragraph()
        size = FONTS["bullet"] if kind in ("b1", "p") else FONTS["subbullet"]
        color = COLOR_TEXTO if kind == "b1" else COLOR_SUBTEXTO
        if kind == "b1":
            p.text = "•  " + text
        elif kind == "b2":
            p.text = "    –  " + text
        else:
            p.text = text
        p.space_after = Pt(8)
        run = p.runs[0]
        run.font.size = size
        run.font.color.rgb = color
        run.font.name = "Segoe UI"


def content_slide(prs, titulo, contenido, discurso, footer_num):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background(slide)
    tf = add_textbox(slide, Inches(0.6), Inches(0.35), Inches(12.1), Inches(1.1))
    add_overline(tf, "CEREBROS DIGITALES · TCS–BANCOLOMBIA")
    add_title(tf, titulo)

    bullets = split_content(contenido)
    tf2 = add_textbox(slide, Inches(0.7), Inches(1.6), Inches(11.9), Inches(5.4))
    add_bullets(tf2, bullets)

    tf3 = add_textbox(slide, Inches(0.6), Inches(7.05), Inches(12.1), Inches(0.4))
    p = tf3.paragraphs[0]
    set_para(p, str(footer_num), FONTS["small"], COLOR_SUBTEXTO, align=PP_ALIGN.RIGHT, space_after=0)

    set_notes(slide, discurso if discurso else "")
    return slide


def build_presentation(slides):
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H

    for s in slides:
        if s["num"] == 1:
            portada(prs, s)
        else:
            contenido = s.get("Contenido", "")
            discurso = s.get("Discurso", "")
            content_slide(prs, s["titulo"], contenido, discurso, s["num"])

    prs.save(OUT_PPTX)


def portada(prs, s):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background(slide)

    if os.path.exists(IMG_GRAFO):
        slide.shapes.add_picture(IMG_GRAFO, 0, 0, width=SLIDE_W, height=SLIDE_H)

    overlay = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SLIDE_W, SLIDE_H)
    overlay.fill.solid()
    overlay.fill.fore_color.rgb = RGBColor(0x0B, 0x0E, 0x14)
    overlay.fill.transparency = 1.0
    overlay.line.fill.background()
    overlay.shadow.inherit = False
    from pptx.oxml.ns import qn
    sp = overlay._element
    srgb = sp.spPr.find(qn("a:solidFill")).find(qn("a:srgbClr"))
    alpha = srgb.makeelement(qn("a:alpha"), {"val": "60000"})
    srgb.append(alpha)

    tf = add_textbox(slide, Inches(0.9), Inches(2.1), Inches(11.5), Inches(3.2),
                     anchor=MSO_ANCHOR.MIDDLE)
    add_overline(tf, "INVESTIGACIÓN Y PROPUESTA")
    p = tf.add_paragraph()
    set_para(p, s.get("Título", "Cerebros Digitales"), FONTS["title"], COLOR_TITULO,
             bold=True, space_after=8)
    sub = s.get("Subtítulo", "")
    if sub:
        p2 = tf.add_paragraph()
        set_para(p2, sub, FONTS["portada_sub"], COLOR_ACENTO, space_after=0)

    tf2 = add_textbox(slide, Inches(0.9), Inches(6.6), Inches(11.5), Inches(0.6))
    p3 = tf2.paragraphs[0]
    set_para(p3, "Sesión de trabajo · 45 minutos · Tu participación construye la propuesta",
             FONTS["small"], COLOR_SUBTEXTO, space_after=0)

    set_notes(slide, s.get("Discurso", ""))


def main():
    slides = parse_guion(GUION)
    if not slides:
        print("No se encontraron diapositivas en el guion", file=sys.stderr)
        sys.exit(1)
    print("Diapositivas del guion: %d" % len(slides))

    data = load_graph_data()
    draw_graph_image(data)
    print("Imagen del grafo: %s" % IMG_GRAFO)

    build_presentation(slides)
    print("Presentación: %s" % OUT_PPTX)


if __name__ == "__main__":
    main()
