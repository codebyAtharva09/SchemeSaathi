"""Builds extra/SchemeSaathi_deck.pptx (python-pptx, no model). Run: python extra/make_slides.py"""
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

HERE = Path(__file__).parent
FONT = "Bahnschrift"
WHITE, CYAN, ORANGE = RGBColor(0xFF, 0xFF, 0xFF), RGBColor(0x35, 0xC3, 0xD6), RGBColor(0xF0, 0x8A, 0x24)
MUTED, NAVY, CREAM = RGBColor(0xB9, 0xCD, 0xDD), RGBColor(0x1B, 0x3A, 0x5C), RGBColor(0xF5, 0xF1, 0xE8)
INK, GREEN, RED, DOT = RGBColor(0x14, 0x22, 0x33), RGBColor(0x2E, 0x9E, 0x6B), RGBColor(0xD0, 0x4A, 0x3C), RGBColor(0x5E, 0x8F, 0xB0)

LINKS = []  # (shape, step) for the clickable tracker; wired to slides at the end
REPO = "https://github.com/codebyAtharva09/SchemeSaathi"
STEPS = ["Problem", "Insight", "Product", "Eligibility", "How", "Data", "Results", "Real farmers", "Criteria", "Next"]

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
BLANK = prs.slide_layouts[5]  # "Title Only": every slide has a real title, which screen readers and document tools read


def background(s):
    pic = s.shapes.add_picture(str(HERE / "deck_bg.png"), 0, 0, prs.slide_width, prs.slide_height)
    pic.name = "Background"
    alt(pic, "Decorative background")
    tree = s.shapes._spTree
    tree.remove(pic._element)
    tree.insert(2, pic._element)


def alt(shape, description):
    shape._element.xpath("./*[1]/p:cNvPr")[0].set("descr", description)


def notes(s, body):
    s.notes_slide.notes_text_frame.text = body


def title_ph(s, headline, x, y, w, h, size, color=WHITE, align=PP_ALIGN.LEFT):
    ph = s.shapes.title
    ph.left, ph.top, ph.width, ph.height = Inches(x), Inches(y), Inches(w), Inches(h)
    tf = ph.text_frame
    tf.word_wrap, tf.vertical_anchor = True, MSO_ANCHOR.TOP
    tf.margin_left = tf.margin_right = Inches(0.02)
    tf.text = headline
    p = tf.paragraphs[0]
    p.alignment = align
    for r in p.runs:
        r.font.name, r.font.size, r.font.bold, r.font.color.rgb = FONT, Pt(size), True, color
    return ph


def text(s, x, y, w, h, runs, size=18, color=WHITE, bold=False, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, spacing=None):
    """runs: str, or list of lines; a line may be a list of (text, color, bold, size) pieces."""
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap, tf.vertical_anchor = True, anchor
    tf.margin_left = tf.margin_right = Inches(0.02)
    lines = runs if isinstance(runs, list) else [runs]
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        if spacing:
            p.space_after = Pt(spacing)
        pieces = line if isinstance(line, list) else [(line, color, bold, size)]
        for t, c, b, sz in pieces:
            r = p.add_run()
            r.text = t
            r.font.name, r.font.size, r.font.bold, r.font.color.rgb = FONT, Pt(sz), b, c
    return tb


def rect(s, x, y, w, h, fill, shape=MSO_SHAPE.RECTANGLE, line=None):
    r = s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    r.fill.solid()
    r.fill.fore_color.rgb = fill
    if line:
        r.line.color.rgb = line
        r.line.width = Pt(1.5)
    else:
        r.line.fill.background()
    r.shadow.inherit = False
    return r


def logos(s, title_slide=False):
    if title_slide:
        alt(s.shapes.add_picture(str(HERE / "logos/techfest_logo.png"), Inches(0.55), Inches(0.38), height=Inches(0.62)), "Techfest, IIT Bombay logo")
        text(s, 1.55, 0.42, 4.5, 0.6, [[("Techfest 2026-27", WHITE, True, 14)], [("IIT Bombay", MUTED, False, 12)]])
        alt(s.shapes.add_picture(str(HERE / "logos/bharatgen_logo_white.png"), Inches(10.35), Inches(0.42), height=Inches(0.55)), "BharatGen logo")
    else:
        alt(s.shapes.add_picture(str(HERE / "logos/techfest_logo.png"), Inches(10.05), Inches(0.33), height=Inches(0.42)), "Techfest, IIT Bombay logo")
        alt(s.shapes.add_picture(str(HERE / "logos/bharatgen_logo_white.png"), Inches(10.85), Inches(0.36), height=Inches(0.38)), "BharatGen logo")


def slide(step, headline, sub=None):
    s = prs.slides.add_slide(BLANK)
    background(s)
    text(s, 0.5, 0.33, 8.5, 0.4, [[("Scheme Saathi", WHITE, True, 14), ("   BharatGen Embeddathon 2026 · Government schemes finder", MUTED, False, 13)]])
    logos(s)
    title_ph(s, headline, 0.5, 0.82, 12.3, 0.9, 34)
    if sub:
        text(s, 0.5, 1.58, 12.3, 0.55, sub, 20, CYAN)
    tracker(s, step)
    return s


def tracker(s, current):
    x0, x1, y = 0.85, 12.45, 6.98
    step = (x1 - x0) / (len(STEPS) - 1)
    line = s.shapes.add_connector(1, Inches(x0), Inches(y), Inches(x1), Inches(y))
    line.line.color.rgb, line.line.width = DOT, Pt(1.25)
    line.line.dash_style = 4
    for i, name in enumerate(STEPS):
        x = x0 + i * step
        done = i <= current
        dot = rect(s, x - 0.08, y - 0.08, 0.16, 0.16, ORANGE if done else DOT, MSO_SHAPE.OVAL)
        lab = text(s, x - 0.7, y + 0.1, 1.4, 0.3, name, 10, WHITE if i == current else MUTED, i == current, PP_ALIGN.CENTER)
        dot.name, lab.name = f"trk_dot_{i}", f"trk_lab_{i}"
        LINKS.append((dot, i)); LINKS.append((lab, i))
    # the "saathi" marker: a small scheme card riding the line above the current step
    mx = x0 + current * step
    # names starting with "!!" tell PowerPoint's Morph transition to glide the marker from slide to slide
    for nm, args in (("!!mk_card", (mx - 0.22, y - 0.52, 0.44, 0.3, CREAM, MSO_SHAPE.ROUNDED_RECTANGLE)),
                     ("!!mk_top", (mx - 0.22, y - 0.52, 0.44, 0.08, ORANGE)),
                     ("!!mk_l1", (mx - 0.14, y - 0.38, 0.28, 0.03, DOT)), ("!!mk_l2", (mx - 0.14, y - 0.32, 0.2, 0.03, DOT))):
        rect(s, *args).name = nm


def card(s, x, y, w, h, title, rows, title_size=17, row_size=17):
    rect(s, x, y, w, 0.55, NAVY)
    text(s, x + 0.25, y + 0.05, w - 0.4, 0.45, title, title_size, WHITE, True, anchor=MSO_ANCHOR.MIDDLE)
    rect(s, x, y + 0.55, w, h - 0.55, CREAM)
    rh = (h - 0.75) / len(rows)
    for i, (k, v, vc) in enumerate(rows):
        ty = y + 0.65 + i * rh
        text(s, x + 0.25, ty, w * 0.64, rh, k, row_size, RGBColor(0x45, 0x55, 0x66), anchor=MSO_ANCHOR.MIDDLE)
        text(s, x + w * 0.45, ty, w * 0.55 - 0.25, rh, v, row_size + 4, vc, True, PP_ALIGN.RIGHT, MSO_ANCHOR.MIDDLE)


def badge(s, x, y, d, top, mid, bottom, fill=GREEN):
    rect(s, x, y, d, d, fill, MSO_SHAPE.STAR_32_POINT if hasattr(MSO_SHAPE, "STAR_32_POINT") else MSO_SHAPE.OVAL)
    rect(s, x + d * 0.1, y + d * 0.1, d * 0.8, d * 0.8, fill, MSO_SHAPE.OVAL, WHITE)
    text(s, x, y + d * 0.2, d, 0.4, top, 12, WHITE, True, PP_ALIGN.CENTER)
    text(s, x, y + d * 0.36, d, 0.6, mid, 30, WHITE, True, PP_ALIGN.CENTER)
    text(s, x, y + d * 0.62, d, 0.4, bottom, 12, WHITE, True, PP_ALIGN.CENTER)


def pill(s, x, y, label, fill=NAVY, color=WHITE, w=None, size=15):
    w = w or 0.25 + 0.13 * len(label)
    r = rect(s, x, y, w, 0.42, fill, MSO_SHAPE.ROUNDED_RECTANGLE)
    tb = text(s, x, y + 0.01, w, 0.4, label, size, color, True, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
    pill.last = (r, tb)
    return w


def button(s, x, y, w, label, url, fill=ORANGE):
    pill(s, x, y, label, fill, WHITE, w, 15)
    for shp in pill.last:
        shp.click_action.hyperlink.address = url
        shp.name = "btn_" + label[:12]


# ---------- 1. Title ----------
s = prs.slides.add_slide(BLANK)
background(s)
logos(s, title_slide=True)
text(s, 0.8, 1.35, 11.7, 0.45, "SAMPLE PROBLEM 1 · GOVERNMENT SCHEMES FINDER", 20, ORANGE, True, PP_ALIGN.CENTER)
text(s, 0.8, 1.8, 11.7, 0.5, "Describe your need in your language. Get the schemes that fit, in any language.", 21, WHITE, align=PP_ALIGN.CENTER)
title_ph(s, "Scheme Saathi", 0.8, 2.25, 11.7, 1.5, 88, align=PP_ALIGN.CENTER)
text(s, 0.8, 3.6, 11.7, 0.7, [[("योजना साथी", CYAN, True, 30), ("  ·  Say it your way. Find what's yours.", CYAN, False, 28)]], align=PP_ALIGN.CENTER)
langs = ["हिन्दी", "தமிழ்", "ಕನ್ನಡ", "বাংলা", "తెలుగు", "मराठी", "ગુજરાતી", "ਪੰਜਾਬੀ", "ଓଡ଼ିଆ", "മലയാളം", "English", "Hinglish"]
for i, l in enumerate(langs):
    pill(s, 1.0 + (i % 6) * 1.5, 4.45 + (i // 6) * 0.55, l, RGBColor(0x1F, 0x4E, 0x76), WHITE, 1.38, 15)
badge(s, 10.55, 4.25, 1.8, "SCHEMES", "4,735", "ONE MODEL")
text(s, 1.0, 5.65, 9.0, 0.5, [[("The only AI model inside: ", MUTED, False, 16), ("Param 2 Embedding", WHITE, True, 16), (" by BharatGen", MUTED, False, 16)]])
text(s, 0.8, 6.85, 11.7, 0.4, [[("Team Regnum Carya", WHITE, True, 15), ("    github.com/codebyAtharva09/SchemeSaathi", MUTED, False, 14)]], align=PP_ALIGN.CENTER)
button(s, 1.0, 6.2, 2.4, "▶  Start the tour", "#next")
button(s, 3.6, 6.2, 2.2, "GitHub repo", REPO, RGBColor(0x1F, 0x4E, 0x76))
button(s, 6.0, 6.2, 2.2, "Results", REPO + "/blob/main/evaluation/results.md", RGBColor(0x1F, 0x4E, 0x76))
TITLE = s

# ---------- 2. Problem ----------
s = slide(0, "4,735 schemes. Most people never find theirs.", "People know their situation, not the scheme name, and the text is often in another language")
card(s, 0.6, 2.35, 6.4, 4.0, "WHAT REAL CALLERS ASK THE KISAN CALL CENTRE", [
    ("Calls about government schemes", "106,066", ORANGE),
    ("…out of logged calls", "1,000,000", INK),
    ("Specific questions we sampled", "148", INK),
    ("Answerable from the catalogue", "128", GREEN),
])
text(s, 7.5, 2.4, 5.3, 3.9, [
    [("What people actually type:", CYAN, True, 18)],
    [("my husband passed away last year and I am 45, is there any monthly pension for me", WHITE, False, 20)],
    [("ಮಹಿಳೆಯರಿಗೆ ಮಾಸಿಕ ಹಣಕಾಸು ನೆರವು", WHITE, False, 20)],
    [("ASKED ABOUT TO SUBSIDY OF POWER TILLER", WHITE, False, 20)],
    [("Real needs. No scheme names. Many languages and scripts.", CYAN, True, 18)],
], spacing=14)

# ---------- 3. Insight ----------
s = slide(1, "Keywords can't cross languages. Meaning can.", "The same Kannada question, searched two ways among 4,735 schemes")
rect(s, 0.6, 2.35, 5.9, 0.55, NAVY)
text(s, 0.85, 2.4, 5.5, 0.45, "QUESTION, IN KANNADA", 17, WHITE, True, anchor=MSO_ANCHOR.MIDDLE)
rect(s, 0.6, 2.9, 5.9, 1.45, CREAM)
text(s, 0.75, 2.95, 5.6, 0.8, "ಮಹಿಳೆಯರಿಗೆ ಮಾಸಿಕ ಹಣಕಾಸು ನೆರವು", 24, INK, True, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
text(s, 0.75, 3.7, 5.6, 0.5, "“monthly financial help for women”", 15, RGBColor(0x45, 0x55, 0x66), False, PP_ALIGN.CENTER)
rect(s, 0.6, 4.6, 2.85, 1.6, RGBColor(0x5A, 0x2A, 0x2A), MSO_SHAPE.ROUNDED_RECTANGLE)
text(s, 0.75, 4.7, 2.6, 1.4, [[("Keyword search", WHITE, True, 18)], [("finds nothing: no shared words", MUTED, False, 15)]], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
rect(s, 3.65, 4.6, 2.85, 1.6, RGBColor(0x1E, 0x5A, 0x44), MSO_SHAPE.ROUNDED_RECTANGLE)
text(s, 3.8, 4.7, 2.6, 1.4, [[("Param 2 Embedding", WHITE, True, 18)], [("Gruha Lakshmi, Karnataka: ₹2,000 a month", MUTED, False, 15)]], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
text(s, 7.1, 2.35, 5.7, 0.5, "Right scheme in top 5, cross-language questions", 18, MUTED)
for i, (lab, val, col) in enumerate([("Keyword search", "12%", RED), ("Scheme Saathi", "100%", GREEN)]):
    text(s, 7.1, 2.95 + i * 1.5, 3.0, 0.6, lab, 22, WHITE)
    text(s, 10.0, 2.75 + i * 1.5, 2.8, 1.0, val, 60, col, True, PP_ALIGN.RIGHT)
text(s, 7.1, 5.95, 5.7, 0.5, "40 held-out questions, 17 of them cross-language", 15, MUTED)

# ---------- 4. Product ----------
s = slide(2, "Any language in. Scheme, reason and documents out.", "Every word shown is the scheme's own text. Nothing is generated.")
alt(s.shapes.add_picture(str(HERE / "screenshot_kannada_crosslingual.jpg"), Inches(0.6), Inches(2.3), width=Inches(7.6)),
    "Screenshot of Scheme Saathi: the Kannada question 'monthly financial help for women' returns Gruha Lakshmi (Karnataka), "
    "a scheme written in Kannada, with similarity 0.82, what you get (Rs 2,000 a month), who can apply, documents and the section that matched.")
for i, (t1, t2) in enumerate([("Cross-language", "Kannada question → scheme written in Kannada; Hindi → English"),
                              ("Why it matched", "the exact section of the scheme text"),
                              ("What you get · who can apply", "plus documents to carry and the official link"),
                              ("Share a search", "every search has its own link (?q=…)")]):
    text(s, 8.55, 2.3 + i * 1.02, 4.3, 1.0, [[(t1, CYAN, True, 18)], [(t2, WHITE, False, 15)]])

# ---------- 5. Eligibility & guards ----------
s = slide(3, "It checks your eligibility, and knows when to say no.", "Plain rules, no model: age, state, gender, income, category")
card(s, 0.6, 2.35, 6.2, 3.9, "GRUHA LAKSHMI · KARNATAKA", [
    ("Lives in Karnataka", "✅", GREEN), ("Female", "✅", GREEN), ("Same search from Gujarat", "❌ hidden", RED), ("Age or income skipped", "never hides", INK)])
for i, (t1, t2) in enumerate([("“No matching scheme”", "8 of 8 off-topic questions refused (IPL score, petrol price); 0 of 40 real ones"),
                              ("“Check your own status”", "payment, instalment and KYC questions get the official helpline, not a guess"),
                              ("Unknown ≠ excluded", "a scheme is never hidden because you skipped a question")]):
    text(s, 7.3, 2.35 + i * 1.3, 5.5, 1.2, [[(t1, CYAN, True, 19)], [(t2, WHITE, False, 16)]])

# ---------- 6. How it works ----------
s = slide(4, "One model. Every call listed. The rest is plain code.", "Param 2 Embedding is the only AI in the product, and a test enforces it")
steps = [("Your question", "any language or script"), ("Clean-up", "CAPITALS fixed (rule)"), ("Param 2", "query + task instruction"),
         ("Compare", "14,205 scheme sections"), ("Rules", "state · named scheme · eligibility"), ("Answer", "scheme's own text + ✅/❌")]
for i, (a, b) in enumerate(steps):
    x = 0.55 + i * 2.1
    hot = i == 2
    rect(s, x, 2.6, 1.9, 1.7, RGBColor(0x1E, 0x5A, 0x44) if hot else NAVY, MSO_SHAPE.ROUNDED_RECTANGLE, CYAN if hot else None)
    text(s, x + 0.08, 2.7, 1.74, 1.5, [[(a, WHITE, True, 18)], [(b, MUTED, False, 13)]], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    if i < len(steps) - 1:
        text(s, x + 1.88, 3.15, 0.3, 0.5, "›", 28, ORANGE, True, PP_ALIGN.CENTER)
for i, (k, v) in enumerate([("Schemes", "embedded once as documents (no instruction), 2,048 numbers each"),
                            ("Each new question", "1 API call, cached; 0 calls for stored ones"),
                            ("Without the API", "stored vectors still work; new questions fall back to keyword search, and the app says so"),
                            ("Proof", "12 offline tests run on every push, including one that bans any other model")]):
    text(s, 0.6, 4.55 + i * 0.44, 12.2, 0.45, [[(k + ":  ", CYAN, True, 15), (v, WHITE, False, 15)]])

# ---------- 7. Data ----------
s = slide(5, "Essentially the whole national catalogue, kept fresh.", "4,735 schemes from 36 states and UTs, plus state schemes stored in their own language")
card(s, 0.6, 2.35, 6.0, 3.9, "WHERE THE SCHEMES COME FROM", [
    ("myScheme dataset (CC-BY-4.0)", "4,644", INK), ("Sept 2026 dataset (Apache-2.0)", "+29", INK),
    ("Written by us, in 8 languages", "62", INK), ("Duplicates removed", "49", RED)])
text(s, 7.1, 2.35, 5.7, 0.5, "A new scheme tomorrow? No retraining.", 22, WHITE, True)
flow = ["Fetch", "Compare fingerprints", "Embed only what changed", "Publish"]
for i, f in enumerate(flow):
    rect(s, 7.1, 3.0 + i * 0.68, 5.6, 0.55, NAVY, MSO_SHAPE.ROUNDED_RECTANGLE)
    text(s, 7.25, 3.0 + i * 0.68, 5.3, 0.55, f"{i + 1}.  {f}", 17, WHITE, anchor=MSO_ANCHOR.MIDDLE)
text(s, 7.1, 5.75, 5.7, 0.6, [[("Proven today: ", CYAN, True, 16), ("29 new schemes → 87 sections embedded in seconds, 14,118 reused", WHITE, False, 16)]])

# ---------- 8. Results ----------
s = slide(6, "Measured on questions we never tuned on.", "Every question is searched against all 4,735 schemes; strict scoring")
alt(s.shapes.add_picture(str(HERE / "results_chart.png"), Inches(0.5), Inches(2.25), width=Inches(7.3)),
    "Bar chart, right scheme ranked first among 4,735 schemes, keyword search vs Scheme Saathi: real farmers (Kisan Call Centre, 44) 50% vs 73%; "
    "held-out situations (40) 32% vs 80%; random catalogue schemes (47) 26% vs 60%; held-out cross-language 6% vs 82%.")
card(s, 8.05, 2.3, 4.8, 3.95, "RIGHT SCHEME IN THE TOP 5", [
    ("Held-out situations (40)", "95%", GREEN), ("Real farmers, specific (44)", "89%", GREEN),
    ("Random catalogue schemes (47)", "79%", GREEN), ("Keyword search, held-out", "38%", RED)], row_size=15)
text(s, 0.6, 6.2, 12.2, 0.4, "Gains over keyword search hold in 95% bootstrap intervals on every test set (e.g. +57 pts, +40 to +72, held-out top 5).", 14, MUTED)

# ---------- 9. Real farmers ----------
s = slide(7, "Tested on real farmers' questions, not just ours.", "Kisan Call Centre logs: 128 scheme questions, searched with the caller's state")
card(s, 0.6, 2.35, 6.0, 3.9, "KISAN CALL CENTRE QUESTIONS", [
    ("Specific needs (44): first / top 5", "73% / 89%", GREEN), ("Scheme named (84): first / top 5", "88% / 95%", GREEN),
    ("Keyword search, specific: top 5", "64%", RED), ("No matching scheme in catalogue", "20 (reported)", ORANGE)], row_size=15)
for i, (t1, t2) in enumerate([("Found: CAPITALS confuse the model", "“ASKED ABOUT TO SUBSIDY OF POWER TILLER” → wrong scheme. Fix: a plain lower-case rule."),
                              ("Found: named schemes must win", "“Kisan Maan-Dhan” ranked below PM-KISAN. Fix: a name-match rule, disclosed as tuned on these questions."),
                              ("Found: real data gaps", "Bihar diesel subsidy, MP loan waiver… listed openly, not hidden.")]):
    text(s, 7.1, 2.35 + i * 1.32, 5.7, 1.25, [[(t1, CYAN, True, 17)], [(t2, WHITE, False, 15)]])

# ---------- 10. Judging criteria ----------
s = slide(8, "How Scheme Saathi meets each judging criterion", "BharatGen's five criteria, with the evidence a judge can check in the repo")
crit = [("Useful", "4,735 schemes; describe your situation, get the scheme, reason, documents, ✅/❌ eligibility", "src/app.py"),
        ("Serves India", "12 Indian languages tested; state schemes kept in their own script; real Kisan Call Centre questions", "evaluation/kcc/"),
        ("Works end to end", "runs offline from stored vectors; 12 tests pass on every push; refresh pipeline proven on 29 new schemes", "tests/, .github/"),
        ("Quality of results", "95% right scheme in top 5 (held-out), 89% (real farmers), +57 pts over keyword search, 95% intervals", "evaluation/results.md"),
        ("Clearly explained", "README lists every model call; limits and misses published; this deck", "README.md")]
for i, (c, ev, where) in enumerate(crit):
    y = 2.3 + i * 0.84
    rect(s, 0.6, y, 2.6, 0.72, NAVY, MSO_SHAPE.ROUNDED_RECTANGLE)
    text(s, 0.7, y, 2.4, 0.72, c, 18, WHITE, True, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
    rect(s, 3.3, y, 9.45, 0.72, CREAM, MSO_SHAPE.ROUNDED_RECTANGLE)
    text(s, 3.45, y, 7.0, 0.72, ev, 14, INK, False, anchor=MSO_ANCHOR.MIDDLE)
    text(s, 10.4, y, 2.25, 0.72, where, 12, RGBColor(0x45, 0x55, 0x66), True, PP_ALIGN.RIGHT, MSO_ANCHOR.MIDDLE)
CRIT = s

# ---------- 11. Next ----------
s = slide(9, "Honest limits, and where we take it next.")
text(s, 0.6, 1.75, 6.0, 0.5, "LIMITS WE MEASURED", 18, ORANGE, True)
text(s, 0.6, 2.25, 6.0, 4.0, ["• Random catalogue schemes: 60% first, 79% top 5. Hundreds of state schemes look alike.",
                               "• Romanised Indian languages (\"Bengal e meyeder…\") are the hardest case.",
                               "• Most dataset text is English; only our 62 schemes are in regional scripts.",
                               "• Eligibility fields were parsed by the dataset's authors and can be wrong."], 16, WHITE, spacing=10)
text(s, 7.0, 1.75, 5.8, 0.5, "NEXT", 18, ORANGE, True)
text(s, 7.0, 2.25, 5.8, 4.0, ["• Nightly refresh from official portals (the workflow is in the repo).",
                               "• WhatsApp and phone (IVR) front end for people who can't type.",
                               "• Helpline and CSC-operator mode: a family profile, alerts when a new scheme fits.",
                               "• Fill the gaps real callers exposed, and report unanswered searches to departments."], 16, WHITE, spacing=10)

# ---------- 11. Close ----------
s = prs.slides.add_slide(BLANK)
background(s)
logos(s, title_slide=True)
title_ph(s, "Scheme Saathi: thank you", 0.8, 2.0, 11.7, 1.3, 64, align=PP_ALIGN.CENTER)
text(s, 0.8, 3.25, 11.7, 0.6, "Say it your way. Find what's yours.", 28, CYAN, align=PP_ALIGN.CENTER)
x = 2.2
for lab in ["4,735 schemes", "12 languages tested", "128 real farmer questions", "1 model"]:
    w = pill(s, x, 4.3, lab, RGBColor(0x1F, 0x4E, 0x76), WHITE, None, 16)
    x += w + 0.2
text(s, 0.8, 5.3, 11.7, 0.5, "github.com/codebyAtharva09/SchemeSaathi", 18, MUTED, align=PP_ALIGN.CENTER)
button(s, 3.3, 5.85, 2.1, "GitHub repo", REPO)
button(s, 5.6, 5.85, 2.1, "Results", REPO + "/blob/main/evaluation/results.md", RGBColor(0x1F, 0x4E, 0x76))
button(s, 7.9, 5.85, 2.1, "↺  Back to start", "#first", RGBColor(0x1F, 0x4E, 0x76))
text(s, 0.8, 6.6, 11.7, 0.5, [[("Team Regnum Carya", WHITE, True, 16), ("  ·  Thank you. Questions?", MUTED, False, 16)]], align=PP_ALIGN.CENTER)


# ---------- Speaker notes: the full story and evidence for each slide ----------
NOTES = [
    "Scheme Saathi (योजना साथी) is a government schemes finder built for the BharatGen Embeddathon 2026 at Techfest, IIT Bombay (sample problem 1). "
    "A citizen describes their situation in their own words and language; the product returns the central and state schemes that fit, even when the scheme text is written in another Indian language, "
    "with what they get, who can apply, documents, the reason it matched and a tick or cross for each eligibility rule. The only AI model inside is BharatGen's Param 2 Embedding. "
    "Catalogue: 4,735 schemes. Languages tested: English, Hindi, Hinglish, Marathi, Gujarati, Bengali, Tamil, Telugu, Kannada, Malayalam, Punjabi, Odia. Code: github.com/codebyAtharva09/SchemeSaathi.",
    "Problem. India has about 4,700 central and state schemes on myScheme, but the people who need them describe a situation, not a scheme name, and often in a language other than the scheme document's. "
    "Evidence of demand: in the public Kisan Call Centre logs, 106,066 of 1,000,000 calls were farmers asking about government schemes. We sampled 148 specific scheme questions; 128 have an answer in our catalogue.",
    "Insight. Keyword search matches words, so it fails across languages and scripts: on our 17 held-out cross-language questions it puts the right scheme in the top 5 only 12% of the time. "
    "Param 2 Embedding matches meaning, so a Kannada question finds Karnataka's Gruha Lakshmi: Scheme Saathi gets 100% in the top 5 on the same questions.",
    "Product. Streamlit app (src/app.py). Each result shows the scheme's own text only (nothing generated), the section that matched, documents and the official link. "
    "Searches can be shared by link; example questions work offline from stored Param 2 vectors; an 'How well it works' tab shows the full evaluation and a 'Model calls' tab lists every call.",
    "Eligibility and safety. Plain rules compare the user's state, gender, age, income and social category with each scheme's rules and show a tick or cross per rule. Unknown answers never hide a scheme. "
    "A similarity threshold says 'no matching scheme' for off-topic questions: 8 of 8 held-out off-topic questions refused, 0 of 40 real ones. Questions about one's own payment status get the official helpline instead of a guess.",
    "How it works. One model: Param 2 Embedding via the event API (POST /v1/embeddings, model param2-embedding). Schemes: 14,205 sections (about, eligibility, benefits) embedded once without an instruction, 2,048 dimensions. "
    "Each new question: one call with a task instruction, then cached. Everything else is plain code: capital-letter clean-up, dot-product ranking, a central/state rule, a scheme-name rule, eligibility rules and the threshold. "
    "Without the API, stored vectors still work and new questions fall back to keyword search. 12 offline tests, including one that fails if any other model library is imported, run on every push.",
    "Data. 4,644 schemes from the public myScheme dataset (CC-BY-4.0), 29 from a newer September 2026 dataset (Apache-2.0), and 62 we wrote, with 14 state schemes stored only in their own language (Tamil, Kannada, Bengali, Marathi, Telugu, Gujarati, Malayalam, Hindi). "
    "49 duplicates removed. A new scheme needs no retraining: update_index.py fingerprints every section and embeds only new or changed ones; adding the 29 new schemes embedded 87 sections and reused 14,118.",
    "Results. Questions never used for tuning, each searched against all 4,735 schemes, strict scoring (only the labelled scheme counts). Right scheme in top 5: held-out situations 95% (keyword search 38%), real farmers' specific questions 89% (64%), "
    "random catalogue schemes 79% (32%), cross-language 100% (12%). Right scheme first: 80%, 73%, 60%, 82%. Paired bootstrap 95% intervals for the gain over keyword search stay above zero on every set, e.g. +57 points (+40 to +72) for held-out top 5. Details: evaluation/results.md.",
    "Real farmers. 148 Kisan Call Centre scheme questions searched with the caller's state; 44 specific needs score 73% first and 89% top 5, 84 that name a scheme score 88% and 95%. "
    "Reading them found three real problems we fixed or reported: CAPITALS confused the model (fixed with a lower-case rule), named schemes could lose to similar ones (fixed with a name rule, disclosed as tuned on these questions), and 20 questions have no scheme in the catalogue (listed as a data gap). Method: evaluation/kcc/README.md.",
    "Judging criteria. Useful: 4,735 schemes, situation in, scheme plus eligibility out. Serves India: 12 Indian languages, state schemes in their own script, real farmers' questions. Works end to end: offline mode, 12 tests on every push, refresh pipeline proven. "
    "Quality of results: 95% top 5 held-out, 89% real farmers, large gains over keyword search with confidence intervals. Clearly explained: README lists every model call, results and limits.",
    "Limits and next steps. Random catalogue schemes reach 60% first and 79% top 5 because many state schemes look alike; romanised Indian-language text is the hardest case; most dataset text is English; eligibility fields were parsed by the dataset authors. "
    "Next: nightly refresh from official portals, WhatsApp and phone (IVR) access, a helpline and CSC-operator mode, and filling the data gaps real callers exposed.",
    "Thank you. Repository: github.com/codebyAtharva09/SchemeSaathi. Team Regnum Carya.",
]
for s_, n in zip(prs.slides, NOTES):
    notes(s_, n)
cp = prs.core_properties
cp.title = "Scheme Saathi: find government schemes in any Indian language (BharatGen Embeddathon 2026)"
cp.author = "Team Regnum Carya"
cp.subject = "Government schemes finder built only on BharatGen Param 2 Embedding"
cp.keywords = "BharatGen, Param 2 Embedding, Embeddathon, Techfest, government schemes, multilingual, cross-lingual retrieval, India"
cp.comments = "Find central and state schemes by describing your situation in any Indian language. 4,735 schemes, 12 languages tested, Param 2 Embedding only."

# Clickable tracker: every step dot/label jumps to its slide (slide 2 = step 0)
slides = list(prs.slides)
for shp, step in LINKS:
    shp.click_action.target_slide = slides[step + 1]
# Title "Start" button jumps to slide 2; close slide "Back" button to slide 1
for s_ in (slides[0], slides[-1]):
    for shp in s_.shapes:
        if shp.name.startswith("btn_") and shp.click_action.hyperlink.address in ("#next", "#first"):
            target = slides[1] if shp.click_action.hyperlink.address == "#next" else slides[0]
            shp.click_action.hyperlink.address = None
            shp.click_action.target_slide = target
prs.save(HERE / "SchemeSaathi_deck.pptx")
print("saved", len(prs.slides), "slides")
