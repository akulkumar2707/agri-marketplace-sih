#!/usr/bin/env python3
"""Generate SIH26132 hackathon presentation."""

from pathlib import Path

from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

ASSETS = Path(__file__).parent / "assets"
OUTPUT = Path(__file__).parent / "SIH26132_Agri_Marketplace.pptx"

# Theme colors
DEEP_GREEN = RGBColor(0x1B, 0x5E, 0x20)
MID_GREEN = RGBColor(0x2E, 0x7D, 0x32)
LIGHT_GREEN = RGBColor(0xE8, 0xF5, 0xE9)
CREAM = RGBColor(0xF7, 0xF3, 0xE8)
GOLD = RGBColor(0xC9, 0xA2, 0x27)
DARK_TEXT = RGBColor(0x1A, 0x1A, 0x1A)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
RED_ACCENT = RGBColor(0xC6, 0x28, 0x28)

FONT_MAIN = "Calibri"
FONT_TITLE = "Calibri Light"


def set_slide_bg(slide, color):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_rect(slide, left, top, width, height, fill_color, line_color=None, line_width=Pt(0)):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if line_color:
        shape.line.color.rgb = line_color
        shape.line.width = line_width
    else:
        shape.line.fill.background()
    return shape


def add_textbox(slide, left, top, width, height, text, size=18, bold=False, color=DARK_TEXT,
                align=PP_ALIGN.LEFT, font=FONT_MAIN, anchor=MSO_ANCHOR.TOP):
    box = slide.shapes.add_textbox(left, top, width, height)
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    p = tf.paragraphs[0]
    p.text = text
    p.alignment = align
    run = p.runs[0]
    run.font.name = font
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    return box


def add_bullet_slide_content(slide, items, left, top, width, height, size=16, color=DARK_TEXT):
    box = slide.shapes.add_textbox(left, top, width, height)
    tf = box.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = item
        p.level = 0
        p.font.name = FONT_MAIN
        p.font.size = Pt(size)
        p.font.color.rgb = color
        p.space_after = Pt(8)
    return box


def add_image_safe(slide, path, left, top, width=None, height=None):
    path = Path(path)
    if path.exists() and path.stat().st_size > 1000:
        try:
            if width and height:
                return slide.shapes.add_picture(str(path), left, top, width=width, height=height)
            return slide.shapes.add_picture(str(path), left, top)
        except Exception:
            pass
    return None


def add_header_bar(slide, title, subtitle=None):
    add_rect(slide, Inches(0), Inches(0), Inches(13.33), Inches(1.05), DEEP_GREEN)
    add_textbox(slide, Inches(0.4), Inches(0.18), Inches(12.5), Inches(0.45), title,
                size=28, bold=True, color=WHITE, font=FONT_TITLE)
    if subtitle:
        add_textbox(slide, Inches(0.4), Inches(0.62), Inches(12.5), Inches(0.35), subtitle,
                    size=14, color=LIGHT_GREEN)


def add_footer(slide, text="SIH 26132 | JUIT Solan | Agri Marketplace"):
    add_rect(slide, Inches(0), Inches(7.05), Inches(13.33), Inches(0.45), DEEP_GREEN)
    add_textbox(slide, Inches(0.4), Inches(7.1), Inches(8), Inches(0.3), text,
                size=11, color=WHITE)
    add_image_safe(slide, ASSETS / "sih_logo.png", Inches(11.2), Inches(7.08), Inches(0.9), Inches(0.38))
    juit = add_image_safe(slide, ASSETS / "juit_logo.png", Inches(12.15), Inches(7.05), Inches(0.95), Inches(0.42))
    if not juit:
        add_textbox(slide, Inches(11.8), Inches(7.08), Inches(1.2), Inches(0.35), "JUIT Solan",
                    size=10, bold=True, color=GOLD, align=PP_ALIGN.RIGHT)


def slide_1_title(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, CREAM)

    # Decorative side panels
    add_rect(slide, Inches(0), Inches(0), Inches(0.35), Inches(7.5), MID_GREEN)
    add_rect(slide, Inches(12.98), Inches(0), Inches(0.35), Inches(7.5), MID_GREEN)
    add_rect(slide, Inches(0.35), Inches(0), Inches(12.63), Inches(1.55), DEEP_GREEN)

    # Logos
    add_image_safe(slide, ASSETS / "sih_logo.png", Inches(0.55), Inches(0.25), Inches(1.55), Inches(0.8))
    juit = add_image_safe(slide, ASSETS / "juit_logo.png", Inches(11.2), Inches(0.22), Inches(1.55), Inches(0.85))
    if not juit:
        add_textbox(slide, Inches(10.6), Inches(0.35), Inches(2.2), Inches(0.6), "JUIT SOLAN",
                    size=22, bold=True, color=GOLD, align=PP_ALIGN.RIGHT)

    add_textbox(slide, Inches(2.3), Inches(0.35), Inches(8.7), Inches(0.55),
                "SMART INDIA HACKATHON 2026", size=30, bold=True, color=WHITE,
                align=PP_ALIGN.CENTER, font=FONT_TITLE)

    # Crop photo strip
    add_image_safe(slide, ASSETS / "crop1.jpg", Inches(0.55), Inches(1.75), Inches(3.8), Inches(2.35))
    add_image_safe(slide, ASSETS / "crop2.jpg", Inches(4.75), Inches(1.75), Inches(3.8), Inches(2.35))
    add_image_safe(slide, ASSETS / "farmer.jpg", Inches(8.95), Inches(1.75), Inches(3.85), Inches(2.35))

    # Theme card
    card = add_rect(slide, Inches(0.55), Inches(4.35), Inches(12.25), Inches(2.35), LIGHT_GREEN, MID_GREEN, Pt(2))
    add_textbox(slide, Inches(0.85), Inches(4.55), Inches(11.7), Inches(1.2),
                "Strengthening market linkages and price discovery for farmers",
                size=24, bold=True, color=DEEP_GREEN, align=PP_ALIGN.CENTER, font=FONT_TITLE)
    add_textbox(slide, Inches(0.85), Inches(5.75), Inches(11.7), Inches(0.55),
                "Problem Statement SIH 26132", size=20, bold=True, color=GOLD, align=PP_ALIGN.CENTER)
    add_textbox(slide, Inches(0.85), Inches(6.25), Inches(11.7), Inches(0.35),
                "Direct farmer–consumer marketplace with live tracking & fair pricing",
                size=14, color=DARK_TEXT, align=PP_ALIGN.CENTER)

    add_footer(slide)


def slide_2_problem(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, CREAM)
    add_header_bar(slide, "The Problem We Are Solving", "Why farmers lose income today")

    add_textbox(slide, Inches(0.55), Inches(1.25), Inches(12.2), Inches(0.55),
                "A large share of farm produce never reaches fair markets — farmers sell at distress prices or waste unsold stock.",
                size=15, color=DARK_TEXT)

    # Pie chart - reasons for unsold / low price
    chart_data = CategoryChartData()
    chart_data.categories = ["Distress sale", "Spoilage / waste", "Middlemen margin", "No buyer link"]
    chart_data.add_series("Farmer loss share (%)", (28, 22, 30, 20))

    chart_frame = slide.shapes.add_chart(
        XL_CHART_TYPE.PIE, Inches(0.55), Inches(1.95), Inches(5.6), Inches(4.5), chart_data
    )
    chart = chart_frame.chart
    chart.has_legend = True
    chart.legend.position = XL_LEGEND_POSITION.BOTTOM
    chart.legend.include_in_layout = False
    chart.chart_title.text_frame.text = "Where farmer income is lost"

    # Bar chart - unsold produce
    bar_data = CategoryChartData()
    bar_data.categories = ["Vegetables", "Fruits", "Grains", "Pulses"]
    bar_data.add_series("Unsold / below MSP (%)", (35, 32, 18, 24))

    bar_frame = slide.shapes.add_chart(
        XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(6.4), Inches(1.95), Inches(6.4), Inches(4.5), bar_data
    )
    bar = bar_frame.chart
    bar.has_legend = False
    bar.chart_title.text_frame.text = "Representative unsold produce (%)"

    merits = [
        "✓  Transparent price discovery — farmers see real demand",
        "✓  Direct market linkage — fewer middlemen, better margins",
        "✓  Reduced spoilage — faster matching of buyer and harvest",
        "✓  Data-driven decisions — know what sells and where",
    ]
    add_bullet_slide_content(slide, merits, Inches(0.55), Inches(6.55), Inches(12.2), Inches(0.55), size=13, color=DEEP_GREEN)
    add_footer(slide)


def slide_3_solution(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, CREAM)
    add_header_bar(slide, "Our Solution — Agri Marketplace Platform",
                   "Strengthening market linkages and price discovery for farmers")

    add_textbox(slide, Inches(0.55), Inches(1.2), Inches(12.2), Inches(0.9),
                "We connect farmers directly to consumers and delivery partners on one digital platform — "
                "fair prices, live order tracking, and zero mandi confusion.",
                size=16, color=DARK_TEXT)

    # Table: farmer journey - they don't have to do complex steps
    rows, cols = 5, 3
    table_shape = slide.shapes.add_table(rows, cols, Inches(0.55), Inches(2.2), Inches(12.2), Inches(3.5))
    table = table_shape.table

    headers = ["Step", "What the farmer does", "What our platform does"]
    data = [
        ["1. Register", "Share name, phone, location once", "Creates farmer profile & geo-tag farm"],
        ["2. List crop", "Enter crop, quantity, price", "Publishes listing to nearby buyers instantly"],
        ["3. Get order", "Tap Accept on phone", "Matches consumer, assigns delivery partner"],
        ["4. Handover", " Give packed produce to partner", "Live tracking + payment confirmation"],
    ]

    col_widths = [Inches(1.2), Inches(5.2), Inches(5.8)]
    for i, w in enumerate(col_widths):
        table.columns[i].width = w

    for c, h in enumerate(headers):
        cell = table.cell(0, c)
        cell.text = h
        for p in cell.text_frame.paragraphs:
            for r in p.runs:
                r.font.bold = True
                r.font.size = Pt(13)
                r.font.name = FONT_MAIN
                r.font.color.rgb = WHITE
        cell.fill.solid()
        cell.fill.fore_color.rgb = DEEP_GREEN

    for r, row in enumerate(data, start=1):
        for c, val in enumerate(row):
            cell = table.cell(r, c)
            cell.text = val
            for p in cell.text_frame.paragraphs:
                for run in p.runs:
                    run.font.size = Pt(12)
                    run.font.name = FONT_MAIN
                    run.font.color.rgb = DARK_TEXT
            if r % 2 == 0:
                cell.fill.solid()
                cell.fill.fore_color.rgb = LIGHT_GREEN

    add_textbox(slide, Inches(0.55), Inches(5.95), Inches(12.2), Inches(0.8),
                "Farmer-friendly design: minimal steps, mobile-first, no paperwork — the platform handles matching, "
                "pricing visibility, and delivery coordination.",
                size=14, bold=True, color=DEEP_GREEN, align=PP_ALIGN.CENTER)

    add_footer(slide)


def slide_4_mandi_comparison(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, CREAM)
    add_header_bar(slide, "How We Are Different from Mandi",
                   "We complement — and in many cases replace — the traditional mandi experience")

    add_textbox(slide, Inches(0.55), Inches(1.15), Inches(12.2), Inches(0.55),
                "We are not rebuilding the mandi gate. We give farmers a direct digital mandi — "
                "same goal (sell produce), better linkage, fairer price discovery.",
                size=15, color=DARK_TEXT)

    rows, cols = 6, 3
    table_shape = slide.shapes.add_table(rows, cols, Inches(0.55), Inches(1.85), Inches(12.2), Inches(4.35))
    table = table_shape.table

    headers = ["Aspect", "Traditional Mandi", "Our Agri Marketplace"]
    comparison = [
        ["Price discovery", "Auction / middlemen decide", "Listed price + consumer demand visible"],
        ["Reach", "Limited to local traders", "Nearby consumers + wider radius search"],
        ["Timing", "Fixed mandi hours & travel", "24×7 listing from farm — sell when ready"],
        ["Transparency", "Commission & cuts unclear", "Order value, quantity & status on app"],
        ["Farmer effort", "Travel, wait, negotiate daily", "Register once → list → accept orders"],
    ]

    for i, w in enumerate([Inches(2.2), Inches(4.8), Inches(5.2)]):
        table.columns[i].width = w

    for c, h in enumerate(headers):
        cell = table.cell(0, c)
        cell.text = h
        for p in cell.text_frame.paragraphs:
            for r in p.runs:
                r.font.bold = True
                r.font.size = Pt(13)
                r.font.name = FONT_MAIN
                r.font.color.rgb = WHITE
        cell.fill.solid()
        cell.fill.fore_color.rgb = DEEP_GREEN

    for r, row in enumerate(comparison, start=1):
        for c, val in enumerate(row):
            cell = table.cell(r, c)
            cell.text = val
            for p in cell.text_frame.paragraphs:
                for run in p.runs:
                    run.font.size = Pt(11)
                    run.font.name = FONT_MAIN
                    run.font.color.rgb = DARK_TEXT
            if c == 2:
                cell.fill.solid()
                cell.fill.fore_color.rgb = LIGHT_GREEN

    add_textbox(slide, Inches(0.55), Inches(6.35), Inches(12.2), Inches(0.45),
                "Bottom line: If mandi works for a farmer, they can still use it — our platform adds direct buyers, "
                "better price visibility, and organized logistics they never had before.",
                size=13, bold=True, color=DEEP_GREEN, align=PP_ALIGN.CENTER)

    add_footer(slide)


def slide_5_more_fixes(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, CREAM)
    add_header_bar(slide, "What Else We Fix", "Problems that were unorganized earlier")

    left_title = add_rect(slide, Inches(0.55), Inches(1.35), Inches(5.9), Inches(0.45), MID_GREEN)
    add_textbox(slide, Inches(0.7), Inches(1.4), Inches(5.6), Inches(0.35),
                "Before (Unorganized)", size=16, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

    right_title = add_rect(slide, Inches(6.85), Inches(1.35), Inches(5.9), Inches(0.45), DEEP_GREEN)
    add_textbox(slide, Inches(7.0), Inches(1.4), Inches(5.6), Inches(0.35),
                "After (Our Platform)", size=16, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

    before = [
        "• Phone calls & WhatsApp for every order",
        "• No record of who bought what at what price",
        "• Delivery arranged separately each time",
        "• Spoilage when buyers not found in time",
        "• Farmers unaware of fair market rates nearby",
        "• Payment delays and disputed quantities",
    ]
    after = [
        "• One app for listing, orders & tracking",
        "• Digital order history & price analytics",
        "• Integrated delivery partner assignment",
        "• Geo-search matches buyers near harvest",
        "• Live price discovery from active listings",
        "• Transparent order status till delivery",
    ]

    add_bullet_slide_content(slide, before, Inches(0.55), Inches(1.95), Inches(5.9), Inches(4.8), size=14, color=RED_ACCENT)
    add_bullet_slide_content(slide, after, Inches(6.85), Inches(1.95), Inches(5.9), Inches(4.8), size=14, color=DEEP_GREEN)

    add_rect(slide, Inches(0.55), Inches(6.55), Inches(12.2), Inches(0.55), LIGHT_GREEN, MID_GREEN, Pt(1))
    add_textbox(slide, Inches(0.75), Inches(6.62), Inches(11.8), Inches(0.4),
                "Tech stack: React frontend • Node.js + Express backend • Firebase (Firestore, Auth, Realtime DB) • Google Maps",
                size=12, color=DARK_TEXT, align=PP_ALIGN.CENTER)

    add_footer(slide)


def slide_6_conclusion(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, CREAM)
    add_header_bar(slide, "Conclusion", "Strengthening market linkages and price discovery for farmers")

    points = [
        "Direct digital link between farmers, consumers & delivery partners",
        "Fair price discovery — farmers set prices, buyers compare transparently",
        "Less waste — faster matching reduces unsold and spoiled produce",
        "Farmer-first UX — minimal steps, no complex mandi travel required",
        "Scalable for SIH 26132 — mock payment, live tracking, Firebase backend",
        "Empowering farmers with data, reach, and organized market access",
    ]

    y = 1.45
    for i, point in enumerate(points, start=1):
        add_rect(slide, Inches(0.55), Inches(y), Inches(0.45), Inches(0.45), GOLD if i % 2 else MID_GREEN)
        add_textbox(slide, Inches(0.62), Inches(y + 0.05), Inches(0.35), Inches(0.35), str(i),
                    size=14, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
        add_textbox(slide, Inches(1.15), Inches(y + 0.05), Inches(11.5), Inches(0.4), point,
                    size=15, color=DARK_TEXT)
        y += 0.72

    add_textbox(slide, Inches(0.55), Inches(6.15), Inches(12.2), Inches(0.45),
                "Thank you | Team Agri Marketplace | SIH 26132 | JUIT Solan",
                size=18, bold=True, color=DEEP_GREEN, align=PP_ALIGN.CENTER, font=FONT_TITLE)

    add_image_safe(slide, ASSETS / "sih_logo.png", Inches(4.8), Inches(5.35), Inches(1.4), Inches(0.72))
    juit = add_image_safe(slide, ASSETS / "juit_logo.png", Inches(7.1), Inches(5.3), Inches(1.5), Inches(0.8))
    if not juit:
        add_textbox(slide, Inches(6.8), Inches(5.45), Inches(2.0), Inches(0.5), "JUIT SOLAN",
                    size=16, bold=True, color=GOLD, align=PP_ALIGN.CENTER)

    add_footer(slide)


def main():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    slide_1_title(prs)
    slide_2_problem(prs)
    slide_3_solution(prs)
    slide_4_mandi_comparison(prs)
    slide_5_more_fixes(prs)
    slide_6_conclusion(prs)

    prs.save(OUTPUT)
    print(f"Created: {OUTPUT}")


if __name__ == "__main__":
    main()
