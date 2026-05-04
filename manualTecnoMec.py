from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white, black
from reportlab.lib.units import mm, cm
from reportlab.platypus import SimpleDocTemplate
import math

W, H = A4

# ── Brand Colors ──────────────────────────────────────────────────────────────
NAVY      = HexColor("#1B2D5E")   # Primary deep navy
STEEL     = HexColor("#4A6080")   # Secondary steel blue
SILVER    = HexColor("#8A9BB0")   # Accent silver
LIGHT_GREY= HexColor("#E8ECF0")   # Background tint
MID_GREY  = HexColor("#C5CDD6")   # Dividers
DARK_TEXT = HexColor("#1A1A2E")   # Body text
ORANGE    = HexColor("#D4531A")   # Alert accent (do not use)
WHITE_WARM= HexColor("#F5F6F8")   # Off-white bg

def draw_logo(c, cx, cy, size=1.0, variant="full"):
    """Draw TecnoMec logo SVG-like with ReportLab primitives."""
    s = size
    
    if variant in ("full", "dark", "light", "icon"):
        # ── Gear ──────────────────────────────────────────────────────────────
        gear_cx = cx + 14*s
        gear_cy = cy + 22*s
        gear_r_outer = 14*s
        gear_r_inner = 9*s
        teeth = 10
        
        gear_color = NAVY if variant in ("full", "dark", "icon") else white
        c.setStrokeColor(gear_color)
        c.setFillColor(gear_color)
        c.setLineWidth(0)
        
        # Draw gear teeth using polygon approximation
        from reportlab.graphics.shapes import Path
        import math
        
        # Build gear path
        path = c.beginPath()
        tooth_angle = 2 * math.pi / teeth
        half_tooth = tooth_angle * 0.25
        
        first = True
        for i in range(teeth):
            angle = i * tooth_angle - math.pi/2
            # outer points
            a1 = angle - half_tooth
            a2 = angle + half_tooth
            x1 = gear_cx + gear_r_outer * math.cos(a1)
            y1 = gear_cy + gear_r_outer * math.sin(a1)
            x2 = gear_cx + gear_r_outer * math.cos(a2)
            y2 = gear_cy + gear_r_outer * math.sin(a2)
            # inner points
            ai1 = a2
            ai2 = a2 + tooth_angle * 0.5
            xi1 = gear_cx + gear_r_inner * math.cos(ai1)
            yi1 = gear_cy + gear_r_inner * math.sin(ai1)
            xi2 = gear_cx + gear_r_inner * math.cos(ai2)
            yi2 = gear_cy + gear_r_inner * math.sin(ai2)
            
            if first:
                path.moveTo(x1, y1)
                first = False
            path.lineTo(x1, y1)
            path.lineTo(x2, y2)
            path.lineTo(xi1, yi1)
            path.lineTo(xi2, yi2)
        
        path.close()
        c.drawPath(path, fill=1, stroke=0)
        
        # Gear center hole
        c.setFillColor(WHITE_WARM if variant == "full" else (NAVY if variant == "light" else white))
        c.circle(gear_cx, gear_cy, 5*s, fill=1, stroke=0)

        # ── Book shape ────────────────────────────────────────────────────────
        bk_color = NAVY if variant in ("full","dark","icon") else white
        c.setStrokeColor(bk_color)
        c.setFillColor(HexColor("#00000000"))  # transparent
        c.setLineWidth(1.8*s)
        # Spine
        c.roundRect(cx - 4*s, cy + 8*s, 6*s, 24*s, 3*s, fill=0, stroke=1)
        # Cover
        c.roundRect(cx, cy + 8*s, 16*s, 24*s, 2*s, fill=0, stroke=1)

        # ── Drawing/sketch lines inside book ──────────────────────────────────
        line_col = SILVER if variant in ("full","dark") else HexColor("#AABBCC")
        c.setStrokeColor(line_col)
        c.setLineWidth(1.5*s)
        # Triangle structure (like a truss)
        pts = [
            (cx + 4*s, cy + 12*s),
            (cx + 14*s, cy + 12*s),
            (cx + 9*s,  cy + 22*s),
        ]
        c.setFillColor(HexColor("#00000000"))
        p2 = c.beginPath()
        p2.moveTo(*pts[0])
        for pt in pts[1:]:
            p2.lineTo(*pt)
        p2.close()
        c.drawPath(p2, fill=0, stroke=1)
        # Cross members
        c.line(pts[0][0], pts[0][1], pts[2][0], pts[2][1])
        c.line(pts[1][0], pts[1][1], pts[2][0], pts[2][1])

    # ── Logotype text ─────────────────────────────────────────────────────────
    if variant != "icon":
        text_color = NAVY if variant in ("full","dark") else white
        sub_color  = STEEL if variant == "full" else (SILVER if variant == "dark" else HexColor("#AABBCC"))
        tag_color  = DARK_TEXT if variant == "full" else (SILVER if variant == "dark" else HexColor("#CCDDEE"))
        
        c.setFillColor(text_color)
        c.setFont("Helvetica-Bold", 26*s)
        c.drawString(cx - 4*s, cy - 2*s, "TecnoMec")
        
        c.setFillColor(sub_color)
        c.setFont("Helvetica", 9*s)
        c.drawString(cx - 4*s, cy - 12*s, "DISEÑO Y INGENIERÍA")
        
        # Divider line
        c.setStrokeColor(sub_color)
        c.setLineWidth(0.8*s)
        c.line(cx - 4*s, cy - 16*s, cx + 70*s, cy - 16*s)
        
        # Tagline
        c.setFillColor(tag_color)
        c.setFont("Helvetica", 6.5*s)
        c.drawString(cx - 4*s, cy - 25*s, "TU ALIADO CONFIABLE EN DISEÑO METALMECÁNICO")


def page_header(c, page_num, section=""):
    """Top bar with brand accent."""
    c.setFillColor(NAVY)
    c.rect(0, H - 18*mm, W, 18*mm, fill=1, stroke=0)
    c.setFillColor(ORANGE)
    c.rect(0, H - 18*mm, 4*mm, 18*mm, fill=1, stroke=0)
    
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 8)
    c.drawString(12*mm, H - 11*mm, "TECNOMEC")
    c.setFont("Helvetica", 8)
    c.drawRightString(W - 12*mm, H - 11*mm, f"MANUAL DE IDENTIDAD DE MARCA  ·  {section}")


def page_footer(c, page_num):
    """Bottom bar with page number."""
    c.setFillColor(LIGHT_GREY)
    c.rect(0, 0, W, 10*mm, fill=1, stroke=0)
    c.setFillColor(NAVY)
    c.rect(0, 0, 4*mm, 10*mm, fill=1, stroke=0)
    c.setFillColor(STEEL)
    c.setFont("Helvetica", 7)
    c.drawString(12*mm, 3.5*mm, "Confidencial — Uso Interno")
    c.drawRightString(W - 12*mm, 3.5*mm, f"{page_num:02d}")


def section_title(c, y, title, subtitle=""):
    c.setFillColor(NAVY)
    c.setFont("Helvetica-Bold", 22)
    c.drawString(20*mm, y, title)
    if subtitle:
        c.setFillColor(STEEL)
        c.setFont("Helvetica", 10)
        c.drawString(20*mm, y - 8*mm, subtitle)
    c.setFillColor(ORANGE)
    c.rect(20*mm, y - 2*mm, 30*mm, 1.5, fill=1, stroke=0)


def body_text(c, x, y, text, width=170*mm, size=9, color=None, font="Helvetica", leading=14):
    from reportlab.pdfbase.pdfmetrics import stringWidth
    if color is None:
        color = DARK_TEXT
    c.setFillColor(color)
    c.setFont(font, size)
    
    words = text.split()
    lines = []
    current = ""
    for word in words:
        test = (current + " " + word).strip()
        if stringWidth(test, font, size) <= width:
            current = test
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    
    for line in lines:
        c.drawString(x, y, line)
        y -= leading
    return y


def color_swatch(c, x, y, color, name, hex_val, cmyk, w=35*mm, h=28*mm):
    c.setFillColor(color)
    c.roundRect(x, y, w, h, 3*mm, fill=1, stroke=0)
    
    # Label below
    c.setFillColor(DARK_TEXT)
    c.setFont("Helvetica-Bold", 8)
    c.drawString(x, y - 5*mm, name)
    c.setFont("Helvetica", 7)
    c.setFillColor(STEEL)
    c.drawString(x, y - 9*mm, hex_val)
    c.drawString(x, y - 13*mm, cmyk)


def draw_construction_grid(c, cx, cy, s=1.0):
    """Logo construction grid — shows proportions."""
    c.setStrokeColor(HexColor("#CC3366"))
    c.setLineWidth(0.4)
    c.setDash([2, 3])
    
    # Bounding boxes
    c.rect(cx - 5*s, cy - 28*s, 82*s, 58*s, fill=0, stroke=1)   # total
    c.rect(cx - 4*s, cy + 7*s, 22*s, 27*s, fill=0, stroke=1)    # icon zone
    c.rect(cx - 5*s, cy - 28*s, 82*s, 30*s, fill=0, stroke=1)   # text zone
    
    # Center lines
    c.line(cx + 36*s, cy - 28*s, cx + 36*s, cy + 30*s)
    c.line(cx - 5*s,  cy, cx + 77*s, cy)
    c.setDash([])
    
    # Measurements labels
    c.setFillColor(HexColor("#CC3366"))
    c.setFont("Helvetica", 5.5)
    c.drawString(cx - 5*s, cy + 38*s, "X = unidad modular")
    c.drawString(cx - 5*s, cy + 34*s, "Ancho total: 9X")
    c.drawString(cx - 5*s, cy + 30*s, "Alto total: 6X")


def draw_mockup_business_card(c, x, y, w=85*mm, h=50*mm, flip=False):
    """Business card mockup."""
    shadow_offset = 2*mm
    c.setFillColor(HexColor("#C5C5C5"))
    c.roundRect(x + shadow_offset, y - shadow_offset, w, h, 3*mm, fill=1, stroke=0)
    
    if not flip:
        # Front — dark
        c.setFillColor(NAVY)
        c.roundRect(x, y, w, h, 3*mm, fill=1, stroke=0)
        c.setFillColor(ORANGE)
        c.rect(x, y, 3*mm, h, fill=1, stroke=0)
        # Mini logo text
        c.setFillColor(white)
        c.setFont("Helvetica-Bold", 11)
        c.drawString(x + 8*mm, y + 33*mm, "TecnoMec")
        c.setFont("Helvetica", 6)
        c.drawString(x + 8*mm, y + 28*mm, "DISEÑO Y INGENIERÍA")
        c.setFillColor(SILVER)
        c.setFont("Helvetica", 6)
        c.drawString(x + 8*mm, y + 10*mm, "Ing. Carlos Méndez")
        c.drawString(x + 8*mm, y + 6*mm, "Director de Proyectos")
        c.drawString(x + 8*mm, y + 2*mm, "+57 300 000 0000  ·  contacto@tecnomec.co")
    else:
        # Back — light
        c.setFillColor(WHITE_WARM)
        c.roundRect(x, y, w, h, 3*mm, fill=1, stroke=0)
        c.setFillColor(LIGHT_GREY)
        c.rect(x + w - 3*mm, y, 3*mm, h, fill=1, stroke=0)
        # Gear watermark
        c.setFillColor(LIGHT_GREY)
        c.circle(x + w/2, y + h/2, 18*mm, fill=1, stroke=0)
        c.setFillColor(NAVY)
        c.setFont("Helvetica-Bold", 9)
        c.drawCentredString(x + w/2, y + h/2 - 3, "TM")
        c.setFillColor(STEEL)
        c.setFont("Helvetica", 6)
        c.drawCentredString(x + w/2, y + 4*mm, "www.tecnomec.co")


def draw_mockup_letterhead(c, x, y, w=75*mm, h=106*mm):
    """Letterhead preview mockup."""
    shadow = 2*mm
    c.setFillColor(HexColor("#BBBBBB"))
    c.rect(x + shadow, y - shadow, w, h, fill=1, stroke=0)
    c.setFillColor(white)
    c.rect(x, y, w, h, fill=1, stroke=0)
    
    # Header strip
    c.setFillColor(NAVY)
    c.rect(x, y + h - 14*mm, w, 14*mm, fill=1, stroke=0)
    c.setFillColor(ORANGE)
    c.rect(x, y + h - 14*mm, 3*mm, 14*mm, fill=1, stroke=0)
    
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 8)
    c.drawString(x + 6*mm, y + h - 8*mm, "TecnoMec")
    c.setFont("Helvetica", 5)
    c.drawString(x + 6*mm, y + h - 12*mm, "DISEÑO Y INGENIERÍA")
    
    # Body lines
    c.setFillColor(LIGHT_GREY)
    for i in range(12):
        lw = w - 10*mm if i % 3 != 2 else w - 20*mm
        c.rect(x + 5*mm, y + h - 24*mm - i*6*mm, lw, 2*mm, fill=1, stroke=0)
    
    # Footer
    c.setFillColor(LIGHT_GREY)
    c.rect(x, y, w, 8*mm, fill=1, stroke=0)
    c.setFillColor(NAVY)
    c.setFont("Helvetica", 4.5)
    c.drawCentredString(x + w/2, y + 3*mm, "www.tecnomec.co  ·  contacto@tecnomec.co  ·  +57 300 000 0000")


def draw_mockup_tshirt(c, cx, cy, size=1.0):
    """Simple t-shirt silhouette mockup."""
    s = size
    c.setFillColor(NAVY)
    
    path = c.beginPath()
    # Body
    path.moveTo(cx - 20*s, cy + 20*s)   # left collar
    path.lineTo(cx - 8*s,  cy + 25*s)   # left neck
    path.curveTo(cx - 4*s, cy + 28*s, cx + 4*s, cy + 28*s, cx + 8*s, cy + 25*s)  # neck curve
    path.lineTo(cx + 20*s, cy + 20*s)   # right collar
    path.lineTo(cx + 35*s, cy + 10*s)   # right sleeve top
    path.lineTo(cx + 32*s, cy + 0*s)    # right sleeve bottom
    path.lineTo(cx + 18*s, cy + 8*s)    # right armpit
    path.lineTo(cx + 18*s, cy - 28*s)   # right body bottom
    path.lineTo(cx - 18*s, cy - 28*s)   # left body bottom
    path.lineTo(cx - 18*s, cy + 8*s)    # left armpit
    path.lineTo(cx - 32*s, cy + 0*s)    # left sleeve bottom
    path.lineTo(cx - 35*s, cy + 10*s)   # left sleeve top
    path.close()
    c.drawPath(path, fill=1, stroke=0)
    
    # Logo on chest
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 7*s)
    c.drawCentredString(cx, cy - 2*s, "TecnoMec")
    c.setFont("Helvetica", 4*s)
    c.drawCentredString(cx, cy - 7*s, "DISEÑO Y INGENIERÍA")


def draw_mockup_helmet(c, cx, cy, size=1.0):
    """Hard hat mockup."""
    s = size
    c.setFillColor(ORANGE)
    
    # Dome
    path = c.beginPath()
    path.moveTo(cx - 22*s, cy)
    path.curveTo(cx - 22*s, cy + 20*s, cx - 10*s, cy + 30*s, cx, cy + 30*s)
    path.curveTo(cx + 10*s, cy + 30*s, cx + 22*s, cy + 20*s, cx + 22*s, cy)
    path.close()
    c.drawPath(path, fill=1, stroke=0)
    
    # Brim
    c.setFillColor(HexColor("#C04010"))
    c.roundRect(cx - 25*s, cy - 4*s, 50*s, 6*s, 1*s, fill=1, stroke=0)
    
    # Logo
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 6*s)
    c.drawCentredString(cx, cy + 10*s, "TM")


# ═══════════════════════════════════════════════════════════════════════════════
# BUILD PDF
# ═══════════════════════════════════════════════════════════════════════════════

output = "/mnt/user-data/outputs/TecnoMec_Manual_de_Marca.pdf"
c = canvas.Canvas(output, pagesize=A4)
c.setTitle("TecnoMec — Manual de Identidad de Marca")
c.setAuthor("TecnoMec Diseño y Ingeniería")

# ─────────────────────────────────────────────────────────────────────────────
# PAGE 1 — COVER
# ─────────────────────────────────────────────────────────────────────────────
c.setFillColor(NAVY)
c.rect(0, 0, W, H, fill=1, stroke=0)

# Geometric accent shapes
c.setFillColor(HexColor("#243570"))
c.rect(0, 0, W, H*0.35, fill=1, stroke=0)

c.setFillColor(ORANGE)
c.rect(0, H*0.35, W, 2*mm, fill=1, stroke=0)

# Large decorative gear circles
c.setStrokeColor(HexColor("#243570"))
c.setLineWidth(1.5)
c.setFillColor(HexColor("#00000000"))
c.circle(W - 30*mm, H - 30*mm, 60*mm, fill=0, stroke=1)
c.circle(W - 30*mm, H - 30*mm, 48*mm, fill=0, stroke=1)
c.circle(W - 30*mm, H - 30*mm, 36*mm, fill=0, stroke=1)

c.setStrokeColor(HexColor("#1B3070"))
c.circle(25*mm, 30*mm, 50*mm, fill=0, stroke=1)
c.circle(25*mm, 30*mm, 38*mm, fill=0, stroke=1)

# Logo on cover
draw_logo(c, cx=20*mm, cy=H*0.55, size=1.4, variant="light")

# Title block
c.setFillColor(white)
c.setFont("Helvetica-Bold", 14)
c.drawString(20*mm, H*0.42, "MANUAL DE IDENTIDAD DE MARCA")
c.setFillColor(SILVER)
c.setFont("Helvetica", 10)
c.drawString(20*mm, H*0.38, "Guía completa del sistema de identidad visual corporativa")

# Bottom bar
c.setFillColor(HexColor("#131F45"))
c.rect(0, 0, W, H*0.12, fill=1, stroke=0)
c.setFillColor(ORANGE)
c.rect(0, H*0.12, W, 1*mm, fill=1, stroke=0)

c.setFillColor(SILVER)
c.setFont("Helvetica", 8)
c.drawString(20*mm, H*0.07, "Versión 1.0  —  2024")
c.drawRightString(W - 20*mm, H*0.07, "Confidencial · Uso interno")

c.setFillColor(white)
c.setFont("Helvetica-Bold", 9)
c.drawString(20*mm, H*0.04, "TecnoMec Diseño y Ingeniería  ·  www.tecnomec.co")

c.showPage()

# ─────────────────────────────────────────────────────────────────────────────
# PAGE 2 — TABLE OF CONTENTS
# ─────────────────────────────────────────────────────────────────────────────
page_header(c, 2, "CONTENIDO")
page_footer(c, 2)

c.setFillColor(NAVY)
c.rect(0, H - 18*mm, W, 18*mm, fill=1, stroke=0)

section_title(c, H - 40*mm, "Contenido del Manual")

items = [
    ("01", "Filosofía de Marca",         "Misión, visión y valores"),
    ("02", "El Logotipo",                 "Anatomía y componentes del logo"),
    ("03", "Versiones del Logo",          "Variantes cromáticas y de uso"),
    ("04", "Zona de Protección",          "Espacio mínimo y tamaños"),
    ("05", "Colores Corporativos",        "Paleta primaria y secundaria"),
    ("06", "Tipografía",                  "Familias tipográficas y jerarquía"),
    ("07", "Usos Incorrectos",            "Prohibiciones de aplicación"),
    ("08", "Aplicaciones",                "Mockups y piezas gráficas"),
    ("09", "Papelería Corporativa",       "Tarjeta, membrete, sobre"),
    ("10", "Identidad Digital",           "Redes sociales e iconografía"),
]

for i, (num, title, desc) in enumerate(items):
    y = H - 65*mm - i * 17*mm
    c.setFillColor(LIGHT_GREY)
    c.roundRect(20*mm, y - 4*mm, 170*mm, 13*mm, 2*mm, fill=1, stroke=0)
    c.setFillColor(NAVY)
    c.roundRect(20*mm, y - 4*mm, 18*mm, 13*mm, 2*mm, fill=1, stroke=0)
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 9)
    c.drawCentredString(29*mm, y + 1*mm, num)
    c.setFillColor(NAVY)
    c.setFont("Helvetica-Bold", 10)
    c.drawString(42*mm, y + 1*mm, title)
    c.setFillColor(STEEL)
    c.setFont("Helvetica", 8)
    c.drawString(42*mm, y - 2.5*mm, desc)
    # dots
    c.setFillColor(MID_GREY)
    for d in range(12):
        c.circle(130*mm + d * 4*mm, y, 0.5*mm, fill=1, stroke=0)

c.showPage()

# ─────────────────────────────────────────────────────────────────────────────
# PAGE 3 — BRAND PHILOSOPHY
# ─────────────────────────────────────────────────────────────────────────────
page_header(c, 3, "01 · FILOSOFÍA DE MARCA")
page_footer(c, 3)

section_title(c, H - 35*mm, "01. Filosofía de Marca", "El alma detrás de TecnoMec")

# Mission
c.setFillColor(NAVY)
c.roundRect(20*mm, H - 80*mm, 78*mm, 48*mm, 3*mm, fill=1, stroke=0)
c.setFillColor(ORANGE)
c.roundRect(20*mm, H - 80*mm, 78*mm, 6*mm, 3*mm, fill=1, stroke=0)
c.setFillColor(white)
c.setFont("Helvetica-Bold", 9)
c.drawString(24*mm, H - 77*mm, "MISIÓN")
c.setFont("Helvetica", 8)
body_text(c, 24*mm, H - 87*mm,
    "Proveer soluciones de ingeniería metalmecánica de alta precisión, "
    "integrando diseño computacional, fabricación avanzada y servicio "
    "personalizado para superar las expectativas de nuestros clientes.",
    width=68*mm, color=white, leading=12)

# Vision
c.setFillColor(LIGHT_GREY)
c.roundRect(112*mm, H - 80*mm, 78*mm, 48*mm, 3*mm, fill=1, stroke=0)
c.setFillColor(NAVY)
c.roundRect(112*mm, H - 80*mm, 78*mm, 6*mm, 3*mm, fill=1, stroke=0)
c.setFillColor(white)
c.setFont("Helvetica-Bold", 9)
c.drawString(116*mm, H - 77*mm, "VISIÓN")
c.setFillColor(DARK_TEXT)
c.setFont("Helvetica", 8)
body_text(c, 116*mm, H - 87*mm,
    "Ser la empresa líder en diseño y manufactura metalmecánica en Colombia, "
    "reconocida por la innovación, la calidad y la confiabilidad de cada "
    "proyecto que emprendemos.",
    width=68*mm, color=DARK_TEXT, leading=12)

# Values
c.setFillColor(DARK_TEXT)
c.setFont("Helvetica-Bold", 12)
c.drawString(20*mm, H - 100*mm, "Valores Corporativos")
c.setFillColor(ORANGE)
c.rect(20*mm, H - 102*mm, 25*mm, 1.2, fill=1, stroke=0)

values = [
    ("Precisión",      "Cada detalle cuenta. Trabajamos con tolerancias exactas."),
    ("Confiabilidad",  "Somos el aliado en quien nuestros clientes confían."),
    ("Innovación",     "Adoptamos tecnología de punta en cada proyecto."),
    ("Integridad",     "Transparencia y honestidad en cada propuesta."),
    ("Compromiso",     "Cumplimos plazos y superamos estándares de calidad."),
    ("Trabajo en equipo", "Colaboramos para construir soluciones superiores."),
]

for i, (val, desc) in enumerate(values):
    col = i % 3
    row = i // 3
    x = 20*mm + col * 60*mm
    y = H - 118*mm - row * 28*mm
    
    c.setFillColor(LIGHT_GREY)
    c.roundRect(x, y, 56*mm, 24*mm, 2*mm, fill=1, stroke=0)
    c.setFillColor(ORANGE)
    c.rect(x, y + 15*mm, 56*mm, 3*mm, fill=1, stroke=0)
    c.setFillColor(NAVY)
    c.setFont("Helvetica-Bold", 8)
    c.drawString(x + 3*mm, y + 16*mm, val.upper())
    c.setFillColor(STEEL)
    c.setFont("Helvetica", 7)
    body_text(c, x + 3*mm, y + 11*mm, desc, width=50*mm, leading=10)

# Brand promise
c.setFillColor(NAVY)
c.roundRect(20*mm, 20*mm, 170*mm, 22*mm, 3*mm, fill=1, stroke=0)
c.setFillColor(ORANGE)
c.rect(20*mm, 20*mm, 4*mm, 22*mm, fill=1, stroke=0)
c.setFillColor(white)
c.setFont("Helvetica-BoldOblique", 11)
c.drawCentredString(W/2, 30*mm, '"Tu aliado confiable en diseño metalmecánico"')
c.setFont("Helvetica", 7.5)
c.setFillColor(SILVER)
c.drawCentredString(W/2, 25*mm, "Promesa de marca — fundamento de toda comunicación TecnoMec")

c.showPage()

# ─────────────────────────────────────────────────────────────────────────────
# PAGE 4 — LOGO ANATOMY
# ─────────────────────────────────────────────────────────────────────────────
page_header(c, 4, "02 · EL LOGOTIPO")
page_footer(c, 4)

section_title(c, H - 35*mm, "02. El Logotipo", "Anatomía y estructura del símbolo")

# Draw main logo large
c.setFillColor(WHITE_WARM)
c.roundRect(20*mm, H - 115*mm, 170*mm, 70*mm, 4*mm, fill=1, stroke=0)
draw_logo(c, cx=55*mm, cy=H - 105*mm, size=1.1, variant="full")

# Callout arrows and labels
callouts = [
    (115*mm, H - 68*mm, "Isotipo: Engranaje industrial"),
    (115*mm, H - 78*mm, "Libro técnico (conocimiento)"),
    (115*mm, H - 88*mm, "Estructura metálica (ingeniería)"),
    (115*mm, H - 100*mm, "Logotipo tipográfico"),
    (115*mm, H - 110*mm, 'Tagline: "Tu aliado confiable..."'),
]
for i, (x, y, label) in enumerate(callouts):
    c.setFillColor(ORANGE)
    c.circle(x - 3*mm, y + 1.5*mm, 1.5*mm, fill=1, stroke=0)
    c.setFillColor(NAVY)
    c.setFont("Helvetica", 8)
    c.drawString(x, y, label)

# Anatomy explanation
c.setFillColor(DARK_TEXT)
c.setFont("Helvetica-Bold", 11)
c.drawString(20*mm, H - 130*mm, "Elementos del Sistema")

elements = [
    ("ISOTIPO", "El engranaje combinado con el libro de diseño técnico y la estructura metálica "
     "representan la fusión entre conocimiento, precisión y tecnología industrial."),
    ("LOGOTIPO", "La tipografía principal 'TecnoMec' usa una sans-serif geométrica bold. "
     "'Tec' y 'Mec' son visualmente equilibrados, reforzando la dualidad técnica."),
    ("DESCRIPTOR", "DISEÑO Y INGENIERÍA aparece en versalitas, reforzando la propuesta de valor."),
    ("TAGLINE", "La frase 'Tu aliado confiable en diseño metalmecánico' es inamovible "
     "y debe aparecer en todas las piezas de comunicación formal."),
]

for i, (ttl, txt) in enumerate(elements):
    y = H - 145*mm - i * 22*mm
    c.setFillColor(NAVY)
    c.roundRect(20*mm, y, 22*mm, 8*mm, 1*mm, fill=1, stroke=0)
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 6.5)
    c.drawCentredString(31*mm, y + 2.5*mm, ttl)
    c.setFillColor(DARK_TEXT)
    c.setFont("Helvetica", 8)
    body_text(c, 46*mm, y + 5*mm, txt, width=142*mm, leading=11)

c.showPage()

# ─────────────────────────────────────────────────────────────────────────────
# PAGE 5 — LOGO VARIANTS
# ─────────────────────────────────────────────────────────────────────────────
page_header(c, 5, "03 · VERSIONES DEL LOGO")
page_footer(c, 5)

section_title(c, H - 35*mm, "03. Versiones del Logo", "Variantes aprobadas para diferentes contextos")

# Variant 1 — Full color
c.setFillColor(WHITE_WARM)
c.roundRect(20*mm, H - 105*mm, 78*mm, 60*mm, 3*mm, fill=1, stroke=0)
draw_logo(c, cx=28*mm, cy=H - 95*mm, size=0.82, variant="full")
c.setFillColor(NAVY)
c.setFont("Helvetica-Bold", 8)
c.drawString(20*mm, H - 110*mm, "VERSIÓN PRINCIPAL")
c.setFillColor(STEEL)
c.setFont("Helvetica", 7)
c.drawString(20*mm, H - 114*mm, "Fondo claro / blanco")

# Variant 2 — Dark background
c.setFillColor(NAVY)
c.roundRect(112*mm, H - 105*mm, 78*mm, 60*mm, 3*mm, fill=1, stroke=0)
draw_logo(c, cx=120*mm, cy=H - 95*mm, size=0.82, variant="light")
c.setFillColor(NAVY)
c.setFont("Helvetica-Bold", 8)
c.drawString(112*mm, H - 110*mm, "VERSIÓN NEGATIVA")
c.setFillColor(STEEL)
c.setFont("Helvetica", 7)
c.drawString(112*mm, H - 114*mm, "Fondo oscuro / navy")

# Variant 3 — Monochrome dark
c.setFillColor(LIGHT_GREY)
c.roundRect(20*mm, H - 185*mm, 78*mm, 60*mm, 3*mm, fill=1, stroke=0)
draw_logo(c, cx=28*mm, cy=H - 175*mm, size=0.82, variant="dark")
c.setFillColor(NAVY)
c.setFont("Helvetica-Bold", 8)
c.drawString(20*mm, H - 190*mm, "VERSIÓN MONOCROMÁTICA")
c.setFillColor(STEEL)
c.setFont("Helvetica", 7)
c.drawString(20*mm, H - 194*mm, "Impresión B/N o fondos grises")

# Variant 4 — Icon only
c.setFillColor(WHITE_WARM)
c.roundRect(112*mm, H - 185*mm, 78*mm, 60*mm, 3*mm, fill=1, stroke=0)
draw_logo(c, cx=140*mm, cy=H - 162*mm, size=0.9, variant="icon")
c.setFillColor(NAVY)
c.setFont("Helvetica-Bold", 8)
c.drawString(112*mm, H - 190*mm, "ISOTIPO SOLO")
c.setFillColor(STEEL)
c.setFont("Helvetica", 7)
c.drawString(112*mm, H - 194*mm, "App icons, sellos, bordados")

# Usage guidance
c.setFillColor(LIGHT_GREY)
c.roundRect(20*mm, 20*mm, 170*mm, 40*mm, 3*mm, fill=1, stroke=0)
c.setFillColor(NAVY)
c.setFont("Helvetica-Bold", 9)
c.drawString(26*mm, 54*mm, "Criterios de selección de variante")
c.setFont("Helvetica", 8)
c.setFillColor(DARK_TEXT)
rules = [
    "· Siempre preferir la versión principal a color sobre fondos blancos o claros.",
    "· Usar la versión negativa (blanca) únicamente sobre fondos navy, oscuros o fotográficos con alta cobertura.",
    "· La versión monocromática es válida solo en documentos impresos en escala de grises o en grabados.",
]
for i, r in enumerate(rules):
    c.drawString(26*mm, 46*mm - i * 8*mm, r)

c.showPage()

# ─────────────────────────────────────────────────────────────────────────────
# PAGE 6 — PROTECTION ZONE & MINIMUM SIZE
# ─────────────────────────────────────────────────────────────────────────────
page_header(c, 6, "04 · ZONA DE PROTECCIÓN")
page_footer(c, 6)

section_title(c, H - 35*mm, "04. Zona de Protección", "Espacio libre mínimo y tamaños de reproducción")

# Protection zone demo
c.setFillColor(WHITE_WARM)
c.roundRect(40*mm, H - 130*mm, 130*mm, 82*mm, 3*mm, fill=1, stroke=0)

# Show exclusion zone
c.setStrokeColor(HexColor("#CC3366"))
c.setLineWidth(0.5)
c.setDash([4, 4])
c.roundRect(52*mm, H - 122*mm, 106*mm, 65*mm, 0, fill=0, stroke=1)
c.setDash([])

draw_logo(c, cx=62*mm, cy=H - 115*mm, size=0.9, variant="full")

# X label markers
c.setFillColor(HexColor("#CC3366"))
c.setFont("Helvetica-Bold", 7)
c.drawString(44*mm, H - 100*mm, "X")
c.drawString(44*mm, H - 108*mm, "↕")
c.drawString(44*mm, H - 93*mm, "↕")
c.drawString(154*mm, H - 100*mm, "X")
c.drawCentredString(105*mm, H - 126*mm, "X")
c.drawCentredString(105*mm, H - 52*mm, "X")

c.setFillColor(HexColor("#CC3366"))
c.setFont("Helvetica", 7)
c.drawString(44*mm, H - 135*mm, "X = altura de la letra 'M' del logotipo")
c.drawString(44*mm, H - 140*mm, "La zona de protección es igual a 1X en todos los lados")

# Minimum sizes
c.setFillColor(DARK_TEXT)
c.setFont("Helvetica-Bold", 11)
c.drawString(20*mm, H - 155*mm, "Tamaños Mínimos de Reproducción")

sizes = [
    ("Digital / Web",       "150 px",  "ancho mínimo"),
    ("Impresión General",   "30 mm",   "ancho mínimo"),
    ("App / Favicon",       "32 px",   "usar isotipo solo"),
    ("Bordado / Grabado",   "25 mm",   "usar isotipo solo"),
]

for i, (ctx, sz, note) in enumerate(sizes):
    x = 20*mm + i * 43*mm
    y = H - 188*mm
    c.setFillColor(LIGHT_GREY)
    c.roundRect(x, y, 40*mm, 28*mm, 2*mm, fill=1, stroke=0)
    c.setFillColor(NAVY)
    c.roundRect(x, y + 20*mm, 40*mm, 8*mm, 2*mm, fill=1, stroke=0)
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 7)
    c.drawCentredString(x + 20*mm, y + 23*mm, ctx.upper())
    c.setFillColor(NAVY)
    c.setFont("Helvetica-Bold", 12)
    c.drawCentredString(x + 20*mm, y + 12*mm, sz)
    c.setFillColor(STEEL)
    c.setFont("Helvetica", 7)
    c.drawCentredString(x + 20*mm, y + 5*mm, note)

c.showPage()

# ─────────────────────────────────────────────────────────────────────────────
# PAGE 7 — CORPORATE COLORS
# ─────────────────────────────────────────────────────────────────────────────
page_header(c, 7, "05 · COLORES CORPORATIVOS")
page_footer(c, 7)

section_title(c, H - 35*mm, "05. Colores Corporativos", "Paleta primaria y secundaria")

c.setFillColor(DARK_TEXT)
c.setFont("Helvetica", 9)
body_text(c, 20*mm, H - 52*mm,
    "Los colores corporativos de TecnoMec transmiten solidez, precisión y confiabilidad. "
    "El azul navy es el color primario y debe dominar todas las comunicaciones. "
    "El naranja industrial actúa como acento de energía y acción.",
    width=170*mm, leading=13)

# Primary palette
c.setFillColor(NAVY)
c.setFont("Helvetica-Bold", 10)
c.drawString(20*mm, H - 82*mm, "PALETA PRIMARIA")
c.setFillColor(ORANGE)
c.rect(20*mm, H - 84*mm, 20*mm, 1.2, fill=1, stroke=0)

primary = [
    (NAVY,   "Navy Principal",  "#1B2D5E", "C:88 M:75 Y:28 K:14"),
    (STEEL,  "Acero",          "#4A6080", "C:58 M:40 Y:23 K:5"),
    (SILVER, "Plata",          "#8A9BB0", "C:30 M:19 Y:11 K:1"),
    (ORANGE, "Naranja Industrial", "#D4531A", "C:5 M:74 Y:100 K:1"),
]

for i, (col, name, hex_v, cmyk) in enumerate(primary):
    x = 20*mm + i * 43*mm
    y = H - 120*mm
    # Large swatch
    c.setFillColor(col)
    c.roundRect(x, y, 40*mm, 30*mm, 3*mm, fill=1, stroke=0)
    # Name
    c.setFillColor(NAVY)
    c.setFont("Helvetica-Bold", 8)
    c.drawString(x, y - 6*mm, name)
    c.setFillColor(STEEL)
    c.setFont("Helvetica", 7)
    c.drawString(x, y - 11*mm, hex_v)
    c.drawString(x, y - 15*mm, cmyk)
    # RGB
    rgb_vals = col.hexval()[1:]
    r = int(rgb_vals[0:2], 16)
    g = int(rgb_vals[2:4], 16)
    b = int(rgb_vals[4:6], 16)
    c.drawString(x, y - 19*mm, f"RGB: {r}, {g}, {b}")

# Secondary palette
c.setFillColor(NAVY)
c.setFont("Helvetica-Bold", 10)
c.drawString(20*mm, H - 165*mm, "PALETA SECUNDARIA / NEUTROS")
c.setFillColor(ORANGE)
c.rect(20*mm, H - 167*mm, 25*mm, 1.2, fill=1, stroke=0)

secondary = [
    (WHITE_WARM,  "Blanco Cálido",  "#F5F6F8", "Fondos principales"),
    (LIGHT_GREY,  "Gris Claro",    "#E8ECF0", "Fondos secundarios"),
    (MID_GREY,    "Gris Medio",    "#C5CDD6", "Divisores y bordes"),
    (DARK_TEXT,   "Texto Oscuro",  "#1A1A2E", "Cuerpo de texto"),
]

for i, (col, name, hex_v, use) in enumerate(secondary):
    x = 20*mm + i * 43*mm
    y = H - 195*mm
    c.setFillColor(col)
    c.roundRect(x, y, 40*mm, 22*mm, 3*mm, fill=1, stroke=0)
    if col == WHITE_WARM or col == LIGHT_GREY:
        c.setStrokeColor(MID_GREY)
        c.setLineWidth(0.5)
        c.roundRect(x, y, 40*mm, 22*mm, 3*mm, fill=0, stroke=1)
    c.setFillColor(NAVY)
    c.setFont("Helvetica-Bold", 7.5)
    c.drawString(x, y - 5*mm, name)
    c.setFillColor(STEEL)
    c.setFont("Helvetica", 7)
    c.drawString(x, y - 9*mm, hex_v)
    c.drawString(x, y - 13*mm, use)

# Color usage proportions bar
c.setFillColor(DARK_TEXT)
c.setFont("Helvetica-Bold", 10)
c.drawString(20*mm, H - 220*mm, "Proporción de Uso Recomendada")

bar_y = H - 230*mm
proportions = [(NAVY, 0.60, "60% Navy"), (STEEL, 0.20, "20% Acero"),
               (LIGHT_GREY, 0.10, "10% Gris"), (ORANGE, 0.10, "10% Naranja")]
x_pos = 20*mm
for col, pct, label in proportions:
    bw = 170*mm * pct
    c.setFillColor(col)
    c.roundRect(x_pos, bar_y, bw - 1*mm, 12*mm, 1*mm, fill=1, stroke=0)
    c.setFillColor(white if col in (NAVY, STEEL) else NAVY)
    c.setFont("Helvetica-Bold", 7)
    c.drawCentredString(x_pos + bw/2, bar_y + 4*mm, label)
    x_pos += bw

c.showPage()

# ─────────────────────────────────────────────────────────────────────────────
# PAGE 8 — TYPOGRAPHY
# ─────────────────────────────────────────────────────────────────────────────
page_header(c, 8, "06 · TIPOGRAFÍA")
page_footer(c, 8)

section_title(c, H - 35*mm, "06. Tipografía Corporativa", "Sistema tipográfico y jerarquía visual")

# Primary font display
c.setFillColor(NAVY)
c.roundRect(20*mm, H - 115*mm, 170*mm, 70*mm, 3*mm, fill=1, stroke=0)

c.setFillColor(white)
c.setFont("Helvetica-Bold", 38)
c.drawString(28*mm, H - 72*mm, "Montserrat")
c.setFont("Helvetica", 11)
c.drawString(28*mm, H - 82*mm, "Tipografía Principal — Headlines y Logotipo")
c.setFont("Helvetica", 9)
c.setFillColor(SILVER)
c.drawString(28*mm, H - 92*mm, "A B C D E F G H I J K L M N O P Q R S T U V W X Y Z")
c.drawString(28*mm, H - 100*mm, "a b c d e f g h i j k l m n o p q r s t u v w x y z")
c.drawString(28*mm, H - 108*mm, "0 1 2 3 4 5 6 7 8 9  ! ? . , : ; ( ) + - = %")

# Weight display
c.setFillColor(WHITE_WARM)
c.roundRect(20*mm, H - 160*mm, 170*mm, 36*mm, 3*mm, fill=1, stroke=0)

weights = [
    ("Helvetica-Bold", "Bold — Títulos, nombres, énfasis fuerte", 11),
    ("Helvetica", "Regular — Subtítulos, etiquetas, UI", 10),
    ("Helvetica-Oblique", "Light Italic — Citas, taglines, apoyo", 9.5),
]
for i, (font, label, sz) in enumerate(weights):
    y = H - 132*mm - i * 10*mm
    c.setFillColor(DARK_TEXT)
    c.setFont(font, sz)
    c.drawString(28*mm, y, label)
    c.setFillColor(STEEL)
    c.setFont("Helvetica", 7)
    c.drawRightString(182*mm, y, font.replace("Helvetica", "Montserrat"))

# Secondary font
c.setFillColor(LIGHT_GREY)
c.roundRect(20*mm, H - 210*mm, 170*mm, 42*mm, 3*mm, fill=1, stroke=0)
c.setFillColor(NAVY)
c.setFont("Helvetica-Bold", 10)
c.drawString(28*mm, H - 176*mm, "TIPOGRAFÍA SECUNDARIA")
c.setFillColor(ORANGE)
c.rect(28*mm, H - 178*mm, 22*mm, 1.2, fill=1, stroke=0)
c.setFillColor(DARK_TEXT)
c.setFont("Helvetica", 22)
c.drawString(28*mm, H - 195*mm, "Open Sans — Cuerpo de texto")
c.setFont("Helvetica", 8)
c.setFillColor(STEEL)
c.drawString(28*mm, H - 205*mm, "Para párrafos largos, documentos técnicos e informes. Tamaño mínimo: 8pt / 11px")

# Type hierarchy table
c.setFillColor(DARK_TEXT)
c.setFont("Helvetica-Bold", 10)
c.drawString(20*mm, H - 225*mm, "Jerarquía Tipográfica")

hierarchy = [
    ("H1 — Titular Principal", "Montserrat Bold", "32–48 pt", NAVY),
    ("H2 — Sección",           "Montserrat Bold", "20–28 pt", NAVY),
    ("H3 — Subtítulo",         "Montserrat Regular", "14–18 pt", STEEL),
    ("Body — Cuerpo",          "Open Sans Regular", "9–11 pt", DARK_TEXT),
    ("Caption — Apoyo",        "Open Sans Light", "7–8 pt", SILVER),
]

for i, (lvl, font, sz, col) in enumerate(hierarchy):
    y = H - 238*mm - i * 10*mm
    c.setFillColor(LIGHT_GREY if i % 2 == 0 else white)
    c.rect(20*mm, y - 2*mm, 170*mm, 9*mm, fill=1, stroke=0)
    c.setFillColor(col)
    c.setFont("Helvetica-Bold", 8)
    c.drawString(24*mm, y + 2*mm, lvl)
    c.setFillColor(STEEL)
    c.setFont("Helvetica", 8)
    c.drawString(90*mm, y + 2*mm, font)
    c.drawString(155*mm, y + 2*mm, sz)

c.showPage()

# ─────────────────────────────────────────────────────────────────────────────
# PAGE 9 — INCORRECT USAGE
# ─────────────────────────────────────────────────────────────────────────────
page_header(c, 9, "07 · USOS INCORRECTOS")
page_footer(c, 9)

section_title(c, H - 35*mm, "07. Usos Incorrectos", "Aplicaciones prohibidas del logotipo")

c.setFillColor(DARK_TEXT)
c.setFont("Helvetica", 9)
c.drawString(20*mm, H - 52*mm, "Para mantener la integridad de la marca, se prohíben estrictamente las siguientes manipulaciones:")

# Grid of don'ts
dont_items = [
    ("No distorsionar",        "Nunca estirar o comprimir\nel logotipo"),
    ("No rotar",               "El logo siempre debe\naparecer en posición horizontal"),
    ("No cambiar colores",     "Solo usar los colores\ncorporativos aprobados"),
    ("No usar efectos",        "Prohibido sombras, brillos,\nbiseles o transparencias"),
    ("No sobre fondos complejos", "Evitar fotografías o\npatrones que reduzcan legibilidad"),
    ("No reemplazar tipografía",  "Nunca sustituir la fuente\ndel logotipo"),
]

for i, (title, desc) in enumerate(dont_items):
    col = i % 3
    row = i // 3
    x = 20*mm + col * 57*mm
    y = H - 145*mm - row * 68*mm
    
    # Box
    c.setFillColor(HexColor("#FFF0EE"))
    c.roundRect(x, y, 53*mm, 58*mm, 3*mm, fill=1, stroke=0)
    c.setStrokeColor(HexColor("#E84040"))
    c.setLineWidth(1.2)
    c.roundRect(x, y, 53*mm, 58*mm, 3*mm, fill=0, stroke=1)
    
    # Red X badge
    c.setFillColor(HexColor("#E84040"))
    c.circle(x + 53*mm - 6*mm, y + 58*mm - 6*mm, 6*mm, fill=1, stroke=0)
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 10)
    c.drawCentredString(x + 47*mm, y + 55*mm, "✕")
    
    # Distorted/modified mini logo preview area
    c.setFillColor(HexColor("#FFE8E4"))
    c.roundRect(x + 4*mm, y + 22*mm, 45*mm, 28*mm, 2*mm, fill=1, stroke=0)
    
    # Draw incorrect variant visually
    c.setFillColor(HexColor("#CCCCCC"))
    c.setFont("Helvetica-Bold", 7)
    if i == 0:  # distort
        c.saveState()
        c.transform(1.4, 0, 0, 0.7, 0, 0)
        c.drawCentredString((x+26.5*mm)/1.4, (y+38*mm)/0.7, "TecnoMec")
        c.restoreState()
    elif i == 1:  # rotate
        c.saveState()
        c.translate(x+26.5*mm, y+36*mm)
        c.rotate(25)
        c.setFillColor(HexColor("#CCCCCC"))
        c.drawCentredString(0, 0, "TecnoMec")
        c.restoreState()
    elif i == 2:  # wrong colors
        c.setFillColor(HexColor("#AA2244"))
        c.setFont("Helvetica-Bold", 9)
        c.drawCentredString(x+26.5*mm, y+35*mm, "TecnoMec")
    elif i == 3:  # effects
        c.setFillColor(HexColor("#AAAAAA"))
        c.setFont("Helvetica-Bold", 9)
        c.drawCentredString(x+26.5*mm+1, y+36*mm-1, "TecnoMec")
        c.setFillColor(HexColor("#CCCCCC"))
        c.drawCentredString(x+26.5*mm, y+36*mm, "TecnoMec")
    elif i == 4:  # busy background
        c.setFillColor(HexColor("#CCCCCC"))
        for rx in range(5):
            for ry in range(4):
                c.roundRect(x+5*mm+rx*8*mm, y+23*mm+ry*6*mm, 6*mm, 4*mm, 1, fill=1, stroke=0)
        c.setFillColor(NAVY)
        c.setFont("Helvetica-Bold", 8)
        c.drawCentredString(x+26.5*mm, y+36*mm, "TecnoMec")
    else:  # wrong font
        c.setFillColor(HexColor("#CCCCCC"))
        c.setFont("Helvetica-Oblique", 10)
        c.drawCentredString(x+26.5*mm, y+36*mm, "TecnoMec")
    
    # Title
    c.setFillColor(HexColor("#C02020"))
    c.setFont("Helvetica-Bold", 8)
    c.drawString(x + 4*mm, y + 16*mm, title)
    c.setFillColor(DARK_TEXT)
    c.setFont("Helvetica", 7)
    lines_d = desc.split("\n")
    for li, ln in enumerate(lines_d):
        c.drawString(x + 4*mm, y + 10*mm - li*8*mm, ln)

c.showPage()

# ─────────────────────────────────────────────────────────────────────────────
# PAGE 10 — MOCKUPS
# ─────────────────────────────────────────────────────────────────────────────
page_header(c, 10, "08 · APLICACIONES")
page_footer(c, 10)

section_title(c, H - 35*mm, "08. Aplicaciones de Marca", "Mockups y piezas representativas")

# Business card
c.setFillColor(DARK_TEXT)
c.setFont("Helvetica-Bold", 9)
c.drawString(20*mm, H - 52*mm, "Tarjeta de Presentación")
draw_mockup_business_card(c, 20*mm, H - 108*mm, flip=False)
draw_mockup_business_card(c, 115*mm, H - 108*mm, flip=True)

# Letterhead
c.setFont("Helvetica-Bold", 9)
c.drawString(20*mm, H - 120*mm, "Membrete Corporativo")
draw_mockup_letterhead(c, 20*mm, H - 240*mm)

# T-shirt mockup
c.setFont("Helvetica-Bold", 9)
c.drawString(112*mm, H - 120*mm, "Uniformes y Dotación")
draw_mockup_tshirt(c, cx=148*mm, cy=H - 185*mm, size=0.9)

# Hard hat
c.setFont("Helvetica-Bold", 9)
c.drawString(20*mm, H - 252*mm, "Casco de Seguridad")
draw_mockup_helmet(c, cx=35*mm, cy=H - 275*mm, size=0.7)

# Pen mockup (simple)
c.setFont("Helvetica-Bold", 9)
c.drawString(75*mm, H - 252*mm, "Artículos Promocionales")
c.setFillColor(NAVY)
c.roundRect(75*mm, H - 278*mm, 95*mm, 8*mm, 4*mm, fill=1, stroke=0)
c.setFillColor(ORANGE)
c.circle(170*mm, H - 274*mm, 5*mm, fill=1, stroke=0)
c.setFillColor(white)
c.setFont("Helvetica-Bold", 6)
c.drawString(85*mm, H - 272.5*mm, "TecnoMec  ·  DISEÑO Y INGENIERÍA")

c.showPage()

# ─────────────────────────────────────────────────────────────────────────────
# PAGE 11 — STATIONERY
# ─────────────────────────────────────────────────────────────────────────────
page_header(c, 11, "09 · PAPELERÍA CORPORATIVA")
page_footer(c, 11)

section_title(c, H - 35*mm, "09. Papelería Corporativa", "Sistema de documentos oficiales")

# Full letterhead mockup — larger
c.setFillColor(white)
c.setStrokeColor(LIGHT_GREY)
c.setLineWidth(0.5)
c.roundRect(20*mm, H - 250*mm, 100*mm, 206*mm, 2*mm, fill=1, stroke=1)

# Header
c.setFillColor(NAVY)
c.rect(20*mm, H - 58*mm, 100*mm, 14*mm, fill=1, stroke=0)
c.setFillColor(ORANGE)
c.rect(20*mm, H - 58*mm, 4*mm, 14*mm, fill=1, stroke=0)
c.setFillColor(white)
c.setFont("Helvetica-Bold", 10)
c.drawString(28*mm, H - 50*mm, "TecnoMec")
c.setFont("Helvetica", 7)
c.drawString(28*mm, H - 55*mm, "DISEÑO Y INGENIERÍA")
c.setFont("Helvetica", 7)
c.drawRightString(116*mm, H - 52*mm, "www.tecnomec.co")

# Date and ref
c.setFillColor(STEEL)
c.setFont("Helvetica", 7)
c.drawString(25*mm, H - 68*mm, "Barranquilla, Mayo 2024")
c.drawString(25*mm, H - 74*mm, "REF: TM-2024-001")

# Recipient
c.setFillColor(DARK_TEXT)
c.setFont("Helvetica-Bold", 7)
c.drawString(25*mm, H - 84*mm, "Señores:")
c.setFont("Helvetica", 7)
c.drawString(25*mm, H - 89*mm, "Cliente Corporativo S.A.S.")
c.drawString(25*mm, H - 94*mm, "Gerencia de Proyectos")

# Body lines
c.setFillColor(LIGHT_GREY)
for i in range(14):
    lw = 84*mm if i % 5 != 4 else 60*mm
    c.rect(25*mm, H - 107*mm - i*7*mm, lw, 2.5*mm, fill=1, stroke=0)

# Signature area
c.setFillColor(NAVY)
c.setFont("Helvetica-Bold", 7)
c.drawString(25*mm, H - 220*mm, "Ing. Director Técnico")
c.setFillColor(STEEL)
c.setFont("Helvetica", 6.5)
c.drawString(25*mm, H - 225*mm, "TecnoMec Diseño y Ingeniería")
c.line(25*mm, H - 218*mm, 75*mm, H - 218*mm)

# Footer strip
c.setFillColor(LIGHT_GREY)
c.rect(20*mm, H - 250*mm, 100*mm, 10*mm, fill=1, stroke=0)
c.setFillColor(NAVY)
c.rect(20*mm, H - 250*mm, 4*mm, 10*mm, fill=1, stroke=0)
c.setFillColor(STEEL)
c.setFont("Helvetica", 5.5)
c.drawString(28*mm, H - 246*mm, "contacto@tecnomec.co  ·  +57 300 000 0000  ·  Barranquilla, Colombia")

# Envelope mockup
c.setFillColor(WHITE_WARM)
c.setStrokeColor(MID_GREY)
c.setLineWidth(0.8)
c.roundRect(132*mm, H - 155*mm, 55*mm, 38*mm, 2*mm, fill=1, stroke=1)
# Envelope flap
c.setStrokeColor(MID_GREY)
c.setLineWidth(0.5)
c.line(132*mm, H - 136*mm, 159.5*mm, H - 155*mm)
c.line(187*mm, H - 136*mm, 159.5*mm, H - 155*mm)
# Left seal
c.setFillColor(NAVY)
c.rect(132*mm, H - 155*mm, 4*mm, 38*mm, fill=1, stroke=0)
# Logo mini
c.setFillColor(NAVY)
c.setFont("Helvetica-Bold", 7)
c.drawString(140*mm, H - 130*mm, "TecnoMec")
c.setFont("Helvetica", 5)
c.setFillColor(STEEL)
c.drawString(140*mm, H - 134*mm, "DISEÑO Y INGENIERÍA")

c.setFont("Helvetica-Bold", 9)
c.setFillColor(DARK_TEXT)
c.drawString(132*mm, H - 160*mm, "Sobre Corporativo")

# Email signature preview
c.setFillColor(LIGHT_GREY)
c.roundRect(132*mm, H - 250*mm, 55*mm, 72*mm, 2*mm, fill=1, stroke=0)
c.setFillColor(NAVY)
c.rect(132*mm, H - 195*mm, 55*mm, 8*mm, fill=1, stroke=0)
c.setFillColor(ORANGE)
c.rect(132*mm, H - 195*mm, 2*mm, 8*mm, fill=1, stroke=0)
c.setFillColor(white)
c.setFont("Helvetica-Bold", 6)
c.drawString(136*mm, H - 190*mm, "TecnoMec  ·  D&I")

c.setFillColor(DARK_TEXT)
c.setFont("Helvetica-Bold", 7)
c.drawString(135*mm, H - 203*mm, "Ing. Carlos Méndez")
c.setFont("Helvetica", 6)
c.setFillColor(STEEL)
c.drawString(135*mm, H - 208*mm, "Director de Proyectos")
c.drawString(135*mm, H - 213*mm, "+57 300 000 0000")
c.drawString(135*mm, H - 218*mm, "carlos@tecnomec.co")
c.setFillColor(ORANGE)
c.rect(135*mm, H - 221*mm, 45*mm, 0.8, fill=1, stroke=0)
c.setFillColor(SILVER)
c.setFont("Helvetica", 5.5)
c.drawString(135*mm, H - 226*mm, "Tu aliado confiable en diseño metalmecánico")

c.setFont("Helvetica-Bold", 9)
c.setFillColor(DARK_TEXT)
c.drawString(132*mm, H - 178*mm, "Firma de Correo Electrónico")

c.showPage()

# ─────────────────────────────────────────────────────────────────────────────
# PAGE 12 — DIGITAL IDENTITY
# ─────────────────────────────────────────────────────────────────────────────
page_header(c, 12, "10 · IDENTIDAD DIGITAL")
page_footer(c, 12)

section_title(c, H - 35*mm, "10. Identidad Digital", "Redes sociales, web e iconografía")

# Profile picture mockup
c.setFillColor(DARK_TEXT)
c.setFont("Helvetica-Bold", 9)
c.drawString(20*mm, H - 52*mm, "Foto de Perfil / Avatar")

# Circle profile
c.setFillColor(NAVY)
c.circle(40*mm, H - 80*mm, 18*mm, fill=1, stroke=0)
c.setFillColor(white)
c.setFont("Helvetica-Bold", 14)
c.drawCentredString(40*mm, H - 84*mm, "TM")

# Square (LinkedIn style)
c.setFillColor(NAVY)
c.roundRect(65*mm, H - 98*mm, 32*mm, 32*mm, 3*mm, fill=1, stroke=0)
c.setFillColor(white)
c.setFont("Helvetica-Bold", 10)
c.drawCentredString(81*mm, H - 80*mm, "TecnoMec")
c.setFont("Helvetica", 6)
c.setFillColor(SILVER)
c.drawCentredString(81*mm, H - 86*mm, "D&I")

# Labels
c.setFillColor(STEEL)
c.setFont("Helvetica", 7)
c.drawCentredString(40*mm, H - 102*mm, "WhatsApp / Twitter")
c.drawCentredString(81*mm, H - 102*mm, "LinkedIn / Meta")

# Cover photo mockup
c.setFillColor(DARK_TEXT)
c.setFont("Helvetica-Bold", 9)
c.drawString(20*mm, H - 115*mm, "Portada para Redes Sociales (LinkedIn / Facebook)")

c.setFillColor(NAVY)
c.roundRect(20*mm, H - 158*mm, 170*mm, 38*mm, 3*mm, fill=1, stroke=0)
c.setFillColor(HexColor("#243570"))
c.rect(20*mm, H - 158*mm, 170*mm, 12*mm, fill=1, stroke=0)
c.setFillColor(ORANGE)
c.rect(20*mm, H - 122*mm, 170*mm, 2*mm, fill=1, stroke=0)

# Decorative
for r in [40, 60, 80]:
    c.setStrokeColor(HexColor("#243570"))
    c.setLineWidth(0.8)
    c.circle(175*mm, H - 140*mm, r*0.6*mm, fill=0, stroke=1)

c.setFillColor(white)
c.setFont("Helvetica-Bold", 16)
c.drawString(30*mm, H - 137*mm, "TecnoMec")
c.setFont("Helvetica", 9)
c.drawString(30*mm, H - 145*mm, "Diseño y Ingeniería  ·  Tu aliado confiable en diseño metalmecánico")
c.setFillColor(SILVER)
c.setFont("Helvetica", 7)
c.drawString(30*mm, H - 153*mm, "www.tecnomec.co  ·  contacto@tecnomec.co")

# Color applications for digital
c.setFillColor(DARK_TEXT)
c.setFont("Helvetica-Bold", 9)
c.drawString(20*mm, H - 172*mm, "Especificaciones de Color para Pantalla (RGB / HEX)")

digital_colors = [
    (NAVY,   "Navy Principal", "#1B2D5E", "rgb(27,45,94)"),
    (STEEL,  "Acero",         "#4A6080", "rgb(74,96,128)"),
    (ORANGE, "Naranja",       "#D4531A", "rgb(212,83,26)"),
    (SILVER, "Plata",         "#8A9BB0", "rgb(138,155,176)"),
]

for i, (col, name, hex_v, rgb) in enumerate(digital_colors):
    x = 20*mm + i * 43*mm
    y = H - 205*mm
    c.setFillColor(col)
    c.roundRect(x, y, 40*mm, 20*mm, 2*mm, fill=1, stroke=0)
    c.setFillColor(NAVY)
    c.setFont("Helvetica-Bold", 7.5)
    c.drawString(x, y - 5*mm, name)
    c.setFillColor(STEEL)
    c.setFont("Helvetica", 6.5)
    c.drawString(x, y - 9.5*mm, hex_v)
    c.drawString(x, y - 13.5*mm, rgb)

# Icon grid
c.setFillColor(DARK_TEXT)
c.setFont("Helvetica-Bold", 9)
c.drawString(20*mm, H - 232*mm, "Iconografía de Línea Recomendada")

icons_desc = ["Engranaje", "Herramientas", "Planos CAD", "Soldadura",
              "Certificado", "Cronómetro", "Estructura", "Contacto"]
for i, icon in enumerate(icons_desc):
    ix = 20*mm + (i % 4) * 43*mm
    iy = H - 260*mm - (i // 4) * 22*mm
    c.setFillColor(LIGHT_GREY)
    c.roundRect(ix, iy, 18*mm, 16*mm, 2*mm, fill=1, stroke=0)
    c.setFillColor(NAVY)
    c.setFont("Helvetica", 5)
    c.drawCentredString(ix + 9*mm, iy + 5*mm, icon)
    c.setFont("Helvetica", 14)
    symbol = ["⚙","🔧","📐","⚡","✓","⏱","🏗","✉"][i]
    c.setFillColor(NAVY)
    c.setFont("Helvetica-Bold", 9)
    c.drawCentredString(ix + 9*mm, iy + 9*mm, "[ ]")

c.showPage()

# ─────────────────────────────────────────────────────────────────────────────
# PAGE 13 — BACK COVER
# ─────────────────────────────────────────────────────────────────────────────
c.setFillColor(DARK_TEXT)
c.rect(0, 0, W, H, fill=1, stroke=0)

c.setFillColor(HexColor("#1B2D5E"))
c.rect(0, 0, W, H*0.5, fill=1, stroke=0)

c.setFillColor(ORANGE)
c.rect(0, H*0.5, W, 2*mm, fill=1, stroke=0)

# Decorative circles
c.setStrokeColor(HexColor("#1B3070"))
c.setLineWidth(1)
for r in [25, 45, 65, 85]:
    c.circle(W - 25*mm, 25*mm, r*mm, fill=0, stroke=1)

# Main message
c.setFillColor(white)
c.setFont("Helvetica-Bold", 20)
c.drawCentredString(W/2, H*0.65, "Construyendo el futuro")
c.setFont("Helvetica-Bold", 20)
c.drawCentredString(W/2, H*0.60, "con precisión e ingeniería.")
c.setFillColor(SILVER)
c.setFont("Helvetica-Oblique", 12)
c.drawCentredString(W/2, H*0.54, '"Tu aliado confiable en diseño metalmecánico"')

# Logo at center bottom half
draw_logo(c, cx=W/2 - 38*mm, cy=H*0.3, size=1.0, variant="light")

# Contact info
c.setFillColor(SILVER)
c.setFont("Helvetica", 8)
c.drawCentredString(W/2, H*0.08, "www.tecnomec.co  ·  contacto@tecnomec.co  ·  +57 300 000 0000")
c.drawCentredString(W/2, H*0.05, "Barranquilla, Colombia")

c.setFillColor(ORANGE)
c.rect(0, 0, W, 3*mm, fill=1, stroke=0)

c.showPage()
