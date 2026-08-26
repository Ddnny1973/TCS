# -*- coding: utf-8 -*-
"""Genera la presentacion PPTX de RAG a partir de guion-rag-v1.md.

- Fondo oscuro 0B0F1A, paleta cian 26C6DA + verde 4CAF50.
- Diagramas de pipeline con componente activo resaltado.
- Layout de dos columnas para diapositivas tecnicas (5, 6, 7).
- Notas del orador por diapositiva.
"""

import os
import re
import sys

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt
from pptx.oxml.ns import qn

BASE = os.path.dirname(os.path.abspath(__file__))
GUION = os.path.join(BASE, "guion-rag-v1.md")
OUT_PPTX = os.path.join(BASE, "Presentacion-RAG-v1.pptx")

# ── Colores ──────────────────────────────────────────────────────────
COLOR_FONDO = RGBColor(0x0B, 0x0F, 0x1A)
COLOR_FONDO_CODIGO = RGBColor(0x1A, 0x20, 0x35)
COLOR_ACENTO = RGBColor(0x26, 0xC6, 0xDA)       # cian
COLOR_ACENTO_ALT = RGBColor(0x4C, 0xAF, 0x50)   # verde
COLOR_TITULO = RGBColor(0xFF, 0xFF, 0xFF)
COLOR_TEXTO = RGBColor(0xDF, 0xE6, 0xF2)
COLOR_SUBTEXTO = RGBColor(0x9A, 0xA7, 0xC0)
COLOR_GRIS = RGBColor(0x55, 0x60, 0x80)
COLOR_ACTIVO = COLOR_ACENTO
COLOR_INACTIVO = RGBColor(0x2A, 0x30, 0x45)
COLOR_GUARDRAILS = RGBColor(0xFF, 0xB7, 0x4D)   # amarillo/naranja

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)

FONTS = {
    "title": Pt(34),
    "slide_title": Pt(26),
    "overline": Pt(12),
    "bullet": Pt(15),
    "subbullet": Pt(13),
    "small": Pt(12),
    "portada_sub": Pt(18),
    "pipeline_label": Pt(10),
    "code": Pt(12),
    "anchor": Pt(16),
}


# ── Parsing del guion ────────────────────────────────────────────────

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
                label = m.group(1).strip()
                rest = m.group(2).strip()
                bullets.append(("b1", label + (": " + rest if rest else "")))
            else:
                bullets.append(("b1", ln[2:].strip()))
        elif ln.startswith("  · "):
            bullets.append(("b2", ln[4:].strip()))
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


# ── Helpers de diseno ────────────────────────────────────────────────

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


def set_para(p, text, size, color, bold=False, align=PP_ALIGN.LEFT, space_after=6, font_name="Segoe UI"):
    p.text = text
    p.alignment = align
    p.space_after = Pt(space_after)
    if p.runs:
        run = p.runs[0]
    else:
        run = p.add_run()
        run.text = text
    run.font.size = size
    run.font.color.rgb = color
    run.font.bold = bold
    run.font.name = font_name


def add_overline(tf, text, color=COLOR_ACENTO):
    p = tf.paragraphs[0]
    set_para(p, text, FONTS["overline"], color, bold=True, space_after=2)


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
        if p.runs:
            run = p.runs[0]
        else:
            run = p.add_run()
            run.text = p.text
        run.font.size = size
        run.font.color.rgb = color
        run.font.name = "Segoe UI"


def add_footer(slide, num):
    tf = add_textbox(slide, Inches(0.6), Inches(7.05), Inches(12.1), Inches(0.4))
    p = tf.paragraphs[0]
    set_para(p, str(num), FONTS["small"], COLOR_SUBTEXTO, align=PP_ALIGN.RIGHT, space_after=0)


def draw_rounded_rect(slide, left, top, width, height, fill_color, border_color=None, radius=Inches(0.1)):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if border_color:
        shape.line.color.rgb = border_color
        shape.line.width = Pt(1.5)
    else:
        shape.line.fill.background()
    shape.shadow.inherit = False
    return shape


def add_label_to_shape(shape, text, font_size=Pt(11), color=COLOR_TEXTO, bold=False):
    tf = shape.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    set_para(p, text, font_size, color, bold=bold, space_after=0)


def draw_arrow(slide, x1, y1, x2, y2, color=COLOR_GRIS, width=Pt(2)):
    connector = slide.shapes.add_connector(
        1, x1, y1, x2, y2  # MSO_CONNECTOR_TYPE.STRAIGHT = 1
    )
    connector.line.color.rgb = color
    connector.line.width = width
    return connector


def draw_pipeline_row(slide, steps, active_step, y_top, label=""):
    """Dibuja una fila de bloques de pipeline.
    steps: lista de (texto, color_override_o_None)
    active_step: indice del paso activo (resaltado en cian)
    """
    n = len(steps)
    total_w = Inches(12.0)
    block_w = Inches(1.6)
    gap = Inches(0.2)
    start_x = Inches(0.7)
    arrow_w = Inches(0.2)

    for i, (text, override_color) in enumerate(steps):
        x = start_x + i * (block_w + gap + arrow_w)
        if i > 0:
            # flecha
            ax1 = x - arrow_w
            ax2 = x
            ay = y_top + block_w / 2
            draw_arrow(slide, ax1, ay, ax2, ay, color=COLOR_GRIS, width=Pt(1.5))

        is_active = (i == active_step)
        fill = COLOR_ACTIVO if is_active else COLOR_INACTIVO
        border = COLOR_ACTIVO if is_active else None
        shape = draw_rounded_rect(slide, x, y_top, block_w, block_w, fill, border)
        txt_color = COLOR_TITULO if is_active else COLOR_SUBTEXTO
        add_label_to_shape(shape, text, Pt(10), txt_color, bold=is_active)


# ── Builder de diapositivas ──────────────────────────────────────────

def slide_portada(prs, s):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background(slide)

    # patron abstracto de nodos (circulos decorativos)
    import random
    random.seed(42)
    for _ in range(40):
        cx = random.uniform(0.5, 12.8)
        cy = random.uniform(0.5, 7.0)
        sz = random.uniform(0.05, 0.25)
        opacity = random.uniform(0.08, 0.25)
        circ = slide.shapes.add_shape(
            MSO_SHAPE.OVAL,
            Inches(cx), Inches(cy), Inches(sz), Inches(sz)
        )
        circ.fill.solid()
        circ.fill.fore_color.rgb = COLOR_ACENTO
        circ.line.fill.background()
        circ.shadow.inherit = False
        # opacity via alpha
        sp = circ._element
        solid = sp.spPr.find(qn("a:solidFill"))
        if solid is not None:
            srgb = solid.find(qn("a:srgbClr"))
            if srgb is not None:
                alpha_el = srgb.makeelement(qn("a:alpha"), {"val": str(int(opacity * 100000))})
                srgb.append(alpha_el)

    # overlay oscuro
    overlay = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SLIDE_W, SLIDE_H)
    overlay.fill.solid()
    overlay.fill.fore_color.rgb = RGBColor(0x0B, 0x0F, 0x1A)
    overlay.line.fill.background()
    overlay.shadow.inherit = False
    sp = overlay._element
    solid = sp.spPr.find(qn("a:solidFill"))
    if solid is not None:
        srgb = solid.find(qn("a:srgbClr"))
        if srgb is not None:
            alpha_el = srgb.makeelement(qn("a:alpha"), {"val": "55000"})
            srgb.append(alpha_el)

    # titulo
    tf = add_textbox(slide, Inches(0.9), Inches(2.0), Inches(11.5), Inches(3.5),
                     anchor=MSO_ANCHOR.MIDDLE)
    add_overline(tf, "TRILOGÍA CHARLAS IA · TCS–BANCOLOMBIA")
    p = tf.add_paragraph()
    set_para(p, s.get("Título", "RAG: cuando la IA conoce tu mundo"),
             FONTS["title"], COLOR_TITULO, bold=True, space_after=10)
    sub = s.get("Subtítulo", "")
    if sub:
        p2 = tf.add_paragraph()
        set_para(p2, sub, FONTS["portada_sub"], COLOR_ACENTO, space_after=0)

    # pie
    tf2 = add_textbox(slide, Inches(0.9), Inches(6.5), Inches(11.5), Inches(0.6))
    p3 = tf2.paragraphs[0]
    set_para(p3, "45 minutos · Charla técnica con demo en vivo · n8n",
             FONTS["small"], COLOR_SUBTEXTO, space_after=0)

    set_notes(slide, s.get("Discurso", ""))


def slideConexion(prs, s):
    """Diapositiva 2: Conexion — 3 tarjetas de trilogia."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background(slide)

    tf = add_textbox(slide, Inches(0.6), Inches(0.35), Inches(12.1), Inches(1.1))
    add_overline(tf, "TRILOGÍA CHARLAS IA · TCS–BANCOLOMBIA")
    add_title(tf, s["titulo"])

    # 3 tarjetas
    tarjetas = [
        ("Charla 1", "Despertemos,\nque nos dejó el bus", "Motivación y\nherramientas IA", False),
        ("Charla 2", "Cerebros\nDigitales", "Metodología\nMarkdown + Git", False),
        ("Charla 3", "RAG", "Conectar\nconocimiento con LLM", True),
    ]
    card_w = Inches(3.5)
    card_h = Inches(3.8)
    gap = Inches(0.4)
    start_x = Inches(0.9)
    y_top = Inches(1.8)

    for i, (label, titulo, desc, active) in enumerate(tarjetas):
        x = start_x + i * (card_w + gap)
        fill = COLOR_FONDO_CODIGO if not active else RGBColor(0x0D, 0x2A, 0x35)
        border = COLOR_GRIS if not active else COLOR_ACENTO
        shape = draw_rounded_rect(slide, x, y_top, card_w, card_h, fill, border)

        tf2 = shape.text_frame
        tf2.word_wrap = True
        tf2.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf2.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        set_para(p, label, Pt(12), COLOR_ACENTO if active else COLOR_SUBTEXTO,
                 bold=True, space_after=10)
        p2 = tf2.add_paragraph()
        p2.alignment = PP_ALIGN.CENTER
        set_para(p2, titulo, Pt(20), COLOR_TITULO, bold=True, space_after=10)
        p3 = tf2.add_paragraph()
        p3.alignment = PP_ALIGN.CENTER
        set_para(p3, desc, Pt(14), COLOR_SUBTEXTO, space_after=0)

    # flecha de flujo debajo
    tf3 = add_textbox(slide, Inches(0.9), Inches(5.9), Inches(11.5), Inches(0.5))
    p = tf3.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    set_para(p, "Motivación  →  Estructura  →  Conexión",
             FONTS["bullet"], COLOR_ACENTO, bold=True, space_after=0)

    add_footer(slide, s["num"])
    set_notes(slide, s.get("Discurso", ""))


def slideProblema(prs, s):
    """Diapositiva 3: El problema sin RAG — dos columnas."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background(slide)

    tf = add_textbox(slide, Inches(0.6), Inches(0.35), Inches(12.1), Inches(1.1))
    add_overline(tf, "TRILOGÍA CHARLAS IA · TCS–BANCOLOMBIA")
    add_title(tf, s["titulo"])

    col_w = Inches(5.5)
    col_h = Inches(4.2)
    gap = Inches(0.5)

    # Columna izquierda: Sin RAG
    x1 = Inches(0.7)
    y = Inches(1.7)
    shape_l = draw_rounded_rect(slide, x1, y, col_w, col_h,
                                COLOR_FONDO_CODIGO, RGBColor(0xE5, 0x73, 0x73))
    tf_l = shape_l.text_frame
    tf_l.word_wrap = True
    tf_l.vertical_anchor = MSO_ANCHOR.TOP
    p = tf_l.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    set_para(p, "✗  Sin RAG", Pt(18), RGBColor(0xE5, 0x73, 0x73), bold=True, space_after=12)
    for line in [
        "El LLM responde con entrenamiento general",
        "Corte de datos: hace meses/años",
        '"¿Arquitectura de ARKIA?" → respuesta inventada',
        "No conoce tus proyectos ni decisiones",
        "Contexto por conversación = workaround frágil",
    ]:
        p2 = tf_l.add_paragraph()
        set_para(p2, "•  " + line, FONTS["bullet"], COLOR_SUBTEXTO, space_after=6)

    # Columna derecha: Con RAG
    x2 = x1 + col_w + gap
    shape_r = draw_rounded_rect(slide, x2, y, col_w, col_h,
                                COLOR_FONDO_CODIGO, COLOR_ACENTO)
    tf_r = shape_r.text_frame
    tf_r.word_wrap = True
    tf_r.vertical_anchor = MSO_ANCHOR.TOP
    p = tf_r.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    set_para(p, "✓  Con RAG", Pt(18), COLOR_ACENTO, bold=True, space_after=12)
    for line in [
        "El LLM accede a tu conocimiento real",
        "Datos actualizados siempre",
        '"¿Arquitectura de ARKIA?" → respuesta precisa',
        "Conoce proyectos, decisiones, contexto",
        "Respuestas trazables a fuentes",
    ]:
        p2 = tf_r.add_paragraph()
        set_para(p2, "•  " + line, FONTS["bullet"], COLOR_TEXTO, space_after=6)

    # frase ancla
    tf4 = add_textbox(slide, Inches(0.7), Inches(6.1), Inches(11.9), Inches(0.6))
    p = tf4.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    set_para(p, '"El LLM más poderoso del mundo no sabe nada de tu empresa a menos que se lo cuentes."',
             FONTS["anchor"], COLOR_ACENTO, bold=True, space_after=0)

    add_footer(slide, s["num"])
    set_notes(slide, s.get("Discurso", ""))


def slideQueEsRAG(prs, s):
    """Diapositiva 4: Que es RAG — diagrama de 4 pasos."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background(slide)

    tf = add_textbox(slide, Inches(0.6), Inches(0.35), Inches(12.1), Inches(1.1))
    add_overline(tf, "TRILOGÍA CHARLAS IA · TCS–BANCOLOMBIA")
    add_title(tf, s["titulo"])

    # Pipeline de 4 pasos
    steps = [
        ("Indexar", None),
        ("Recuperar", None),
        ("Aumentar", None),
        ("Generar", None),
    ]
    y_pipe = Inches(2.0)
    n = len(steps)
    block_w = Inches(2.4)
    gap = Inches(0.3)
    arrow_gap = Inches(0.25)
    total = n * block_w + (n - 1) * (gap + arrow_gap)
    start_x = (Inches(13.333) - total) / 2

    colores_pasos = [COLOR_GRIS, COLOR_ACENTO, COLOR_ACENTO_ALT, COLOR_ACENTO]
    for i, (text, _) in enumerate(steps):
        x = start_x + i * (block_w + gap + arrow_gap)
        if i > 0:
            ax = x - arrow_gap
            ay = y_pipe + block_w / 2
            draw_arrow(slide, ax, ay, x, ay, color=COLOR_GRIS, width=Pt(2))
        fill = colores_pasos[i]
        shape = draw_rounded_rect(slide, x, y_pipe, block_w, block_w, fill)
        txt_c = COLOR_FONDO if i < 2 else COLOR_TITULO
        add_label_to_shape(shape, text, Pt(16), txt_c, bold=True)

    # bullets debajo
    bullets = split_content(s.get("Contenido", ""))
    tf2 = add_textbox(slide, Inches(0.7), Inches(4.6), Inches(11.9), Inches(2.5))
    add_bullets(tf2, bullets)

    add_footer(slide, s["num"])
    set_notes(slide, s.get("Discurso", ""))


def slideIngesta(prs, s):
    """Diapositiva 5: Fase de Ingesta — pipeline 1-5 + dos columnas."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background(slide)

    tf = add_textbox(slide, Inches(0.6), Inches(0.35), Inches(12.1), Inches(1.1))
    add_overline(tf, "TRILOGÍA CHARLAS IA · TCS–BANCOLOMBIA · PIPELINE RAG")
    add_title(tf, s["titulo"])

    # Pipeline mini con pasos 1-5
    steps = ["Data\nSources", "Doc\nLoader", "Text\nSplitter", "Embedding\nModel", "Vector\nStore"]
    y_pipe = Inches(1.5)
    block_w = Inches(1.8)
    gap = Inches(0.15)
    arrow_gap = Inches(0.2)
    n = len(steps)
    total = n * block_w + (n - 1) * (gap + arrow_gap)
    start_x = (Inches(13.333) - total) / 2

    for i, text in enumerate(steps):
        x = start_x + i * (block_w + gap + arrow_gap)
        if i > 0:
            ax = x - arrow_gap
            ay = y_pipe + Inches(0.55)
            draw_arrow(slide, ax, ay, x, ay, color=COLOR_GRIS, width=Pt(1.5))
        fill = COLOR_ACTIVO  # todos activos en ingesta
        shape = draw_rounded_rect(slide, x, y_pipe, block_w, Inches(1.1), fill)
        add_label_to_shape(shape, text, Pt(10), COLOR_FONDO, bold=True)

    # Dos columnas: izquierda bullets, derecha ejemplo
    col_w_l = Inches(5.8)
    col_w_r = Inches(5.8)
    y_col = Inches(2.9)

    # Izquierda: contenido
    shape_l = draw_rounded_rect(slide, Inches(0.7), y_col, col_w_l, Inches(4.0),
                                COLOR_FONDO_CODIGO)
    tf_l = shape_l.text_frame
    tf_l.word_wrap = True
    tf_l.vertical_anchor = MSO_ANCHOR.TOP
    #-parsear contenido en bullets
    contenido = s.get("Contenido", "")
    lines = [ln.rstrip() for ln in contenido.splitlines() if ln.strip().startswith("- ")]
    p = tf_l.paragraphs[0]
    first = True
    for ln in lines:
        ln_text = ln[2:].strip()
        if first:
            set_para(p, "•  " + ln_text, FONTS["bullet"], COLOR_TEXTO, space_after=6)
            first = False
        else:
            p2 = tf_l.add_paragraph()
            set_para(p2, "•  " + ln_text, FONTS["bullet"], COLOR_TEXTO, space_after=6)

    # Derecha: ejemplo de codigo
    shape_r = draw_rounded_rect(slide, Inches(0.7) + col_w_l + Inches(0.3), y_col,
                                col_w_r, Inches(4.0), COLOR_FONDO_CODIGO, COLOR_GRIS)
    tf_r = shape_r.text_frame
    tf_r.word_wrap = True
    tf_r.vertical_anchor = MSO_ANCHOR.TOP
    ejemplo = (
        'Ejemplo — Paso 4 (Embedding):\n'
        '"arquitectura de microservicios"\n'
        '  → [0.21, -0.45, 0.87, 0.03, ...]\n'
        '  (1536 dimensiones)\n\n'
        'Ejemplo — Paso 5 (Vector Store):\n'
        '{\n'
        '  "id": "doc-042-chunk-3",\n'
        '  "embedding": [0.21, ...],\n'
        '  "text": "La arquitectura de microservicios...",\n'
        '  "metadata": {\n'
        '    "source": "arkia-vision.md",\n'
        '    "chunk_index": 3\n'
        '  }\n'
        '}'
    )
    p = tf_r.paragraphs[0]
    set_para(p, ejemplo, FONTS["code"], COLOR_TEXTO, font_name="Consolas", space_after=0)

    add_footer(slide, s["num"])
    set_notes(slide, s.get("Discurso", ""))


def slideConsulta(prs, s):
    """Diapositiva 6: Fase de Consulta — pipeline 6-8 + dos columnas."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background(slide)

    tf = add_textbox(slide, Inches(0.6), Inches(0.35), Inches(12.1), Inches(1.1))
    add_overline(tf, "TRILOGÍA CHARLAS IA · TCS–BANCOLOMBIA · PIPELINE RAG")
    add_title(tf, s["titulo"])

    # Pipeline mini: pasos anteriores en gris, 6-8 activos
    steps = ["Doc\nLoader", "Text\nSplitter", "Embedding\nModel", "Vector\nStore",
             "Query\nEncoder", "Retriever", "Reranker"]
    y_pipe = Inches(1.5)
    block_w = Inches(1.45)
    gap = Inches(0.1)
    arrow_gap = Inches(0.15)
    n = len(steps)
    total = n * block_w + (n - 1) * (gap + arrow_gap)
    start_x = (Inches(13.333) - total) / 2

    for i, text in enumerate(steps):
        x = start_x + i * (block_w + gap + arrow_gap)
        if i > 0:
            ax = x - arrow_gap
            ay = y_pipe + Inches(0.45)
            draw_arrow(slide, ax, ay, x, ay, color=COLOR_GRIS, width=Pt(1.2))
        is_active = i >= 4  # pasos 5,6,7 (indices 4,5,6)
        fill = COLOR_ACTIVO if is_active else COLOR_INACTIVO
        shape = draw_rounded_rect(slide, x, y_pipe, block_w, Inches(0.9), fill)
        txt_c = COLOR_FONDO if is_active else COLOR_SUBTEXTO
        add_label_to_shape(shape, text, Pt(9), txt_c, bold=is_active)

    # Dos columnas
    col_w = Inches(5.8)
    y_col = Inches(2.5)

    shape_l = draw_rounded_rect(slide, Inches(0.7), y_col, col_w, Inches(4.6),
                                COLOR_FONDO_CODIGO)
    tf_l = shape_l.text_frame
    tf_l.word_wrap = True
    tf_l.vertical_anchor = MSO_ANCHOR.TOP
    contenido = s.get("Contenido", "")
    lines = [ln.rstrip() for ln in contenido.splitlines() if ln.strip().startswith("- ")]
    p = tf_l.paragraphs[0]
    first = True
    for ln in lines:
        ln_text = ln[2:].strip()
        if first:
            set_para(p, "•  " + ln_text, FONTS["bullet"], COLOR_TEXTO, space_after=6)
            first = False
        else:
            p2 = tf_l.add_paragraph()
            set_para(p2, "•  " + ln_text, FONTS["bullet"], COLOR_TEXTO, space_after=6)

    shape_r = draw_rounded_rect(slide, Inches(0.7) + col_w + Inches(0.3), y_col,
                                col_w, Inches(4.6), COLOR_FONDO_CODIGO, COLOR_GRIS)
    tf_r = shape_r.text_frame
    tf_r.word_wrap = True
    tf_r.vertical_anchor = MSO_ANCHOR.TOP
    ejemplo = (
        'Paso 6 — Query Encoder:\n'
        '  Pregunta: "¿Arquitectura de ARKIA?"\n'
        '  → MISMO modelo embedding\n'
        '  → [0.18, -0.42, 0.91, 0.05, ...]\n\n'
        'Paso 7 — Retriever (similitud coseno):\n'
        '  query_vec · doc_vec / (|q|·|d|)\n'
        '  Top-3 más similares:\n'
        '    1. arkia-vision.md (0.94)\n'
        '    2. arkia-componentes.md (0.87)\n'
        '    3. arkia-deploy.md (0.79)\n\n'
        'Paso 8 — Reranker (cross-encoder):\n'
        '  Re-evalúa query+chunk en par\n'
        '  Más preciso, más costoso'
    )
    p = tf_r.paragraphs[0]
    set_para(p, ejemplo, FONTS["code"], COLOR_TEXTO, font_name="Consolas", space_after=0)

    add_footer(slide, s["num"])
    set_notes(slide, s.get("Discurso", ""))


def slideGeneracion(prs, s):
    """Diapositiva 7: Generacion y Guardrails — pipeline 9-11 + guardrails."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background(slide)

    tf = add_textbox(slide, Inches(0.6), Inches(0.35), Inches(12.1), Inches(1.1))
    add_overline(tf, "TRILOGÍA CHARLAS IA · TCS–BANCOLOMBIA · PIPELINE RAG")
    add_title(tf, s["titulo"])

    # Pipeline mini completo: 1-11, activos 8,9,10
    steps_all = ["Sources", "Loader", "Split", "Embed", "VStore",
                 "QEnc", "Retrieve", "Rerank", "Prompt\nBuilder", "LLM", "Response\n+Cite"]
    y_pipe = Inches(1.5)
    block_w = Inches(0.95)
    gap = Inches(0.05)
    arrow_gap = Inches(0.1)
    n = len(steps_all)
    total = n * block_w + (n - 1) * (gap + arrow_gap)
    start_x = (Inches(13.333) - total) / 2

    for i, text in enumerate(steps_all):
        x = start_x + i * (block_w + gap + arrow_gap)
        if i > 0:
            ax = x - arrow_gap
            ay = y_pipe + Inches(0.35)
            draw_arrow(slide, ax, ay, x, ay, color=COLOR_GRIS, width=Pt(1))
        is_active = i >= 8  # pasos 9,10,11
        fill = COLOR_ACTIVO if is_active else COLOR_INACTIVO
        shape = draw_rounded_rect(slide, x, y_pipe, block_w, Inches(0.7), fill)
        txt_c = COLOR_FONDO if is_active else COLOR_SUBTEXTO
        add_label_to_shape(shape, text, Pt(7), txt_c, bold=is_active)

    # Dos columnas
    col_w = Inches(5.8)
    y_col = Inches(2.3)

    shape_l = draw_rounded_rect(slide, Inches(0.7), y_col, col_w, Inches(4.0),
                                COLOR_FONDO_CODIGO)
    tf_l = shape_l.text_frame
    tf_l.word_wrap = True
    tf_l.vertical_anchor = MSO_ANCHOR.TOP
    contenido = s.get("Contenido", "")
    lines = [ln.rstrip() for ln in contenido.splitlines() if ln.strip().startswith("- ")]
    p = tf_l.paragraphs[0]
    first = True
    for ln in lines:
        ln_text = ln[2:].strip()
        if first:
            set_para(p, "•  " + ln_text, FONTS["bullet"], COLOR_TEXTO, space_after=5)
            first = False
        else:
            p2 = tf_l.add_paragraph()
            set_para(p2, "•  " + ln_text, FONTS["bullet"], COLOR_TEXTO, space_after=5)

    # Derecha: Guardrails
    shape_r = draw_rounded_rect(slide, Inches(0.7) + col_w + Inches(0.3), y_col,
                                col_w, Inches(4.0), COLOR_FONDO_CODIGO, COLOR_GUARDRAILS)
    tf_r = shape_r.text_frame
    tf_r.word_wrap = True
    tf_r.vertical_anchor = MSO_ANCHOR.TOP
    guardrails = [
        ("Input Guardrails", "Filtrar queries dañinas, PII, fuera de scope"),
        ("Output Guardrails", "Validar respuesta anclada en docs (anti-alucinación)"),
        ("Audit Log", "Trazabilidad: qué se preguntó + qué docs se usaron"),
        ("Access Control", "Quién puede consultar qué base de conocimiento"),
    ]
    p = tf_r.paragraphs[0]
    set_para(p, "🛡  GUARDRAILS", Pt(14), COLOR_GUARDRAILS, bold=True, space_after=10)
    for titulo, desc in guardrails:
        p2 = tf_r.add_paragraph()
        set_para(p2, titulo, Pt(12), COLOR_TITULO, bold=True, space_after=2)
        p3 = tf_r.add_paragraph()
        set_para(p3, desc, FONTS["small"], COLOR_SUBTEXTO, space_after=8)

    # frase ancla
    tf3 = add_textbox(slide, Inches(0.7), Inches(5.9), Inches(11.9), Inches(0.5))
    p = tf3.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    set_para(p, '"El LLM entra al final del pipeline, no al principio."',
             FONTS["anchor"], COLOR_ACENTO, bold=True, space_after=0)

    add_footer(slide, s["num"])
    set_notes(slide, s.get("Discurso", ""))


def slideDemo(prs, s):
    """Diapositiva 8: Demo en vivo."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background(slide)

    tf = add_textbox(slide, Inches(0.6), Inches(0.35), Inches(12.1), Inches(1.1))
    add_overline(tf, "TRILOGÍA CHARLAS IA · TCS–BANCOLOMBIA")
    add_title(tf, s["titulo"])

    # caja central grande
    shape = draw_rounded_rect(slide, Inches(1.5), Inches(1.7), Inches(10.3), Inches(4.8),
                              COLOR_FONDO_CODIGO, COLOR_ACENTO)
    tf2 = shape.text_frame
    tf2.word_wrap = True
    tf2.vertical_anchor = MSO_ANCHOR.MIDDLE

    p = tf2.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    set_para(p, "DEMO EN VIVO", Pt(28), COLOR_ACENTO, bold=True, space_after=16)

    p2 = tf2.add_paragraph()
    p2.alignment = PP_ALIGN.CENTER
    set_para(p2, "n8n · Workflow RAG completo", Pt(18), COLOR_TITULO, bold=True, space_after=20)

    demo_items = [
        "Nodo de ingesta: leer archivos Markdown del Cerebro Digital",
        "Nodo de chunking y embedding",
        "Nodo de vector store (inserción)",
        "Trigger de consulta: preguntar algo sobre los docs",
        "Nodo de retrieval: qué chunks devuelve",
        "Nodo de LLM: respuesta con contexto",
    ]
    for item in demo_items:
        p3 = tf2.add_paragraph()
        p3.alignment = PP_ALIGN.LEFT
        set_para(p3, "▸  " + item, Pt(14), COLOR_TEXTO, space_after=6)

    # nota
    tf3 = add_textbox(slide, Inches(1.5), Inches(6.6), Inches(10.3), Inches(0.5))
    p = tf3.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    set_para(p, "Tener el workflow abierto y listo antes de la charla. Backup: capturas del workflow.",
             FONTS["small"], COLOR_SUBTEXTO, space_after=0)

    add_footer(slide, s["num"])
    set_notes(slide, s.get("Discurso", ""))


def slideCundo(prs, s):
    """Diapositiva 9: Cuando usar RAG — tabla comparativa."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background(slide)

    tf = add_textbox(slide, Inches(0.6), Inches(0.35), Inches(12.1), Inches(1.1))
    add_overline(tf, "TRILOGÍA CHARLAS IA · TCS–BANCOLOMBIA")
    add_title(tf, s["titulo"])

    # Tabla comparativa
    headers = ["Criterio", "RAG", "Fine-tuning", "Prompt largo"]
    rows = [
        ["Costo", "Bajo", "Alto", "Medio"],
        ["Actualización", "Instantánea", "Re-entrenar", "Reescribir prompt"],
        ["Trazabilidad", "Excelente", "Mala", "Ninguna"],
        ["Escalabilidad", "Excelente", "Limitada", "Limitada"],
        ["Precisión", "Alta (con buenos docs)", "Depende del training", "Baja si corpus grande"],
        ["Cuándo usar", "Conocimiento interno y cambiante", "Cambiar estilo/behaviour", "Corpus pequeño"],
    ]

    table_left = Inches(0.7)
    table_top = Inches(1.7)
    table_w = Inches(11.9)
    row_h = Inches(0.55)
    col_widths = [Inches(2.2), Inches(3.2), Inches(3.2), Inches(3.2)]

    # header
    x = table_left
    for i, (header, cw) in enumerate(zip(headers, col_widths)):
        shape = draw_rounded_rect(slide, x, table_top, cw - Inches(0.05), row_h,
                                  COLOR_ACENTO if i == 1 else COLOR_INACTIVO)
        add_label_to_shape(shape, header, Pt(13), COLOR_FONDO if i == 1 else COLOR_TITULO, bold=True)
        x += cw

    # rows
    for r, row in enumerate(rows):
        y = table_top + (r + 1) * row_h
        x = table_left
        for c, (cell, cw) in enumerate(zip(row, col_widths)):
            fill = COLOR_FONDO_CODIGO if c != 1 else RGBColor(0x0D, 0x2A, 0x35)
            shape = draw_rounded_rect(slide, x, y, cw - Inches(0.05), row_h, fill)
            txt_c = COLOR_TEXTO if c != 1 else COLOR_ACENTO
            add_label_to_shape(shape, cell, Pt(11), txt_c, bold=(c == 0))
            x += cw

    # bullets adicionales
    bullets = split_content(s.get("Contenido", ""))
    # solo los ultimos bullets (los que no estan en la tabla)
    tf2 = add_textbox(slide, Inches(0.7), Inches(5.6), Inches(11.9), Inches(1.5))
    add_bullets(tf2, bullets[-2:])  # ultimos 2 puntos

    add_footer(slide, s["num"])
    set_notes(slide, s.get("Discurso", ""))


def slideCierre(prs, s):
    """Diapositiva 10: Cierre y siguientes pasos."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background(slide)

    tf = add_textbox(slide, Inches(0.6), Inches(0.35), Inches(12.1), Inches(1.1))
    add_overline(tf, "TRILOGÍA CHARLAS IA · TCS–BANCOLOMBIA")
    add_title(tf, s["titulo"])

    # frase ancla grande
    tf2 = add_textbox(slide, Inches(0.7), Inches(1.5), Inches(11.9), Inches(1.2),
                      anchor=MSO_ANCHOR.MIDDLE)
    p = tf2.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    set_para(p, '"Ya tienes el conocimiento. RAG es el motor."',
             Pt(24), COLOR_ACENTO, bold=True, space_after=0)

    # 3 tarjetas de accion
    tarjetas = [
        ("1", "Explorar", "Usar el workflow de n8n\nde la demo (disponible en el repo)"),
        ("2", "Identificar", "Qué docs de tu equipo\nresponderían preguntas frecuentes"),
        ("3", "Evaluar", "NotebookLM para empezar,\nn8n/LangChain para producción"),
    ]
    card_w = Inches(3.5)
    card_h = Inches(3.0)
    gap = Inches(0.4)
    start_x = Inches(0.9)
    y_top = Inches(3.0)

    for i, (num, titulo, desc) in enumerate(tarjetas):
        x = start_x + i * (card_w + gap)
        shape = draw_rounded_rect(slide, x, y_top, card_w, card_h,
                                  COLOR_FONDO_CODIGO, COLOR_ACENTO_ALT)
        tf3 = shape.text_frame
        tf3.word_wrap = True
        tf3.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf3.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        set_para(p, num, Pt(32), COLOR_ACENTO_ALT, bold=True, space_after=6)
        p2 = tf3.add_paragraph()
        p2.alignment = PP_ALIGN.CENTER
        set_para(p2, titulo, Pt(18), COLOR_TITULO, bold=True, space_after=8)
        p3 = tf3.add_paragraph()
        p3.alignment = PP_ALIGN.CENTER
        set_para(p3, desc, Pt(13), COLOR_SUBTEXTO, space_after=0)

    add_footer(slide, s["num"])
    set_notes(slide, s.get("Discurso", ""))


# ── Build ────────────────────────────────────────────────────────────

SLIDE_BUILDERS = {
    1: slide_portada,
    2: slideConexion,
    3: slideProblema,
    4: slideQueEsRAG,
    5: slideIngesta,
    6: slideConsulta,
    7: slideGeneracion,
    8: slideDemo,
    9: slideCundo,
    10: slideCierre,
}


def build_presentation(slides):
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H

    for s in slides:
        builder = SLIDE_BUILDERS.get(s["num"])
        if builder:
            builder(prs, s)
        else:
            # fallback generico
            slide = prs.slides.add_slide(prs.slide_layouts[6])
            add_background(slide)
            tf = add_textbox(slide, Inches(0.6), Inches(0.35), Inches(12.1), Inches(1.1))
            add_overline(tf, "TRILOGÍA CHARLAS IA · TCS–BANCOLOMBIA")
            add_title(tf, s["titulo"])
            bullets = split_content(s.get("Contenido", ""))
            tf2 = add_textbox(slide, Inches(0.7), Inches(1.6), Inches(11.9), Inches(5.4))
            add_bullets(tf2, bullets)
            add_footer(slide, s["num"])
            set_notes(slide, s.get("Discurso", ""))

    prs.save(OUT_PPTX)


def main():
    slides = parse_guion(GUION)
    if not slides:
        print("No se encontraron diapositivas en el guion", file=sys.stderr)
        sys.exit(1)
    print("Diapositivas del guion: %d" % len(slides))
    build_presentation(slides)
    print("Presentacion: %s" % OUT_PPTX)


if __name__ == "__main__":
    main()
