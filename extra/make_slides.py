"""Builds extra/SchemeSaathi_slides.pptx (python-pptx, no model)."""
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.util import Inches, Pt

HERE = Path(__file__).parent
BLUE, INK, GREY, LIGHT = RGBColor(0x1F, 0x5F, 0xBF), RGBColor(0x1A, 0x1A, 0x2E), RGBColor(0x5A, 0x5F, 0x6B), RGBColor(0xEE, 0xF3, 0xFB)
prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
BLANK = prs.slide_layouts[6]


def text(slide, x, y, w, h, lines, size=20, color=INK, bold=False):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    for i, line in enumerate(lines if isinstance(lines, list) else [lines]):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = line
        p.font.size, p.font.color.rgb, p.font.bold = Pt(size), color, bold
        p.space_after = Pt(8)
    return tb


def title(slide, t, sub=None):
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(0.12))
    bar.fill.solid(); bar.fill.fore_color.rgb = BLUE; bar.line.fill.background()
    text(slide, 0.6, 0.35, 12, 0.9, t, 34, INK, True)
    if sub:
        text(slide, 0.6, 1.15, 12, 0.6, sub, 18, GREY)


def box(slide, x, y, w, h, label, fill=LIGHT, size=15):
    s = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    s.fill.solid(); s.fill.fore_color.rgb = fill; s.line.color.rgb = BLUE
    tf = s.text_frame; tf.word_wrap = True
    tf.paragraphs[0].text = label
    tf.paragraphs[0].font.size, tf.paragraphs[0].font.color.rgb = Pt(size), INK
    return s


# 1. Title
s = prs.slides.add_slide(BLANK)
text(s, 0.8, 2.0, 11.5, 1.2, "Scheme Saathi · योजना साथी", 54, BLUE, True)
text(s, 0.8, 3.3, 11.5, 1.2, "Describe your life in your own language. Find the government schemes that fit, even when they are written in another one.", 24, INK)
text(s, 0.8, 5.4, 11.5, 0.9, ["Team Regnum Carya · BharatGen Embeddathon 2026, Techfest IIT Bombay", "The only AI model inside: Param 2 Embedding"], 16, GREY)

# 2. Problem
s = prs.slides.add_slide(BLANK)
title(s, "The people who need schemes most can't find them")
text(s, 0.6, 1.6, 7.2, 5, [
    "• 4,700+ central and state schemes, spread across portals and PDFs.",
    "• People don't know scheme names. They know their situation: \"my husband died\", \"I need a pump for my field\".",
    "• Many state schemes are written only in the state's language, or only in English.",
    "• Keyword search fails across languages: it ranks the right scheme first for only 6% of cross-language questions in our test.",
], 20)
box(s, 8.3, 1.8, 4.4, 2.0, "106,066 of 1,000,000 Kisan Call Centre calls\nwere farmers asking about government schemes\n(public KCC logs)", size=17)
box(s, 8.3, 4.2, 4.4, 1.6, "Who uses it: citizens, and the CSC operators, ASHA workers and helpline staff who help them", size=16)

# 3. Product
s = prs.slides.add_slide(BLANK)
title(s, "Ask in any language. Get the schemes, the reason, and your eligibility")
s.shapes.add_picture(str(HERE / "screenshot_kannada_crosslingual.jpg"), Inches(0.5), Inches(1.6), width=Inches(7.6))
text(s, 8.4, 1.6, 4.6, 5.5, [
    "• Kannada question → Karnataka scheme stored in Kannada; Hindi question → English central scheme.",
    "• \"Why it matched\": the exact section of the scheme text.",
    "• ✅/❌ for each rule you answered: state, age, gender, income, category.",
    "• Off-topic? \"No matching scheme\", instead of a random one.",
    "• Every word shown is the scheme's own text. Nothing is generated.",
], 17)

# 4. How it works
s = prs.slides.add_slide(BLANK)
title(s, "How it works: one model, every call listed", "Param 2 Embedding is the only AI model. Everything else is plain code.")
steps = ["Question\n(any language)", "Clean-up\n(rules)", "Param 2\nquery + instruction", "Compare with 14,118\nscheme sections", "State / central rule\n+ eligibility rules", "Scheme's own text\n+ reason + ✅/❌"]
for i, st in enumerate(steps):
    box(s, 0.4 + i * 2.13, 2.4, 1.95, 1.5, st, fill=RGBColor(0xDC, 0xE8, 0xFA) if i == 2 else LIGHT, size=14)
text(s, 0.6, 4.4, 12, 2.6, [
    "• 4,706 schemes: 4,644 from the public myScheme dataset (CC-BY-4.0) + 62 written by us, with state schemes in Tamil, Kannada, Bengali, Marathi, Telugu, Gujarati and Malayalam.",
    "• Schemes are embedded once, as documents with no instruction. Each question takes one call, with a task instruction (per the model card).",
    "• New or changed schemes: only those are re-embedded (update_index.py). No retraining, no LLM.",
], 17)

# 5. Results
s = prs.slides.add_slide(BLANK)
title(s, "Results: questions never used for tuning, searched against all 4,706 schemes")
s.shapes.add_picture(str(HERE / "results_chart.png"), Inches(0.4), Inches(1.5), width=Inches(7.4))
text(s, 8.0, 1.6, 5.0, 5.6, [
    "Right scheme in top 5:",
    "• Real farmers (Kisan Call Centre): 84% (keyword search: 61%)",
    "• 40 held-out situations, 12 languages: 95% (38%)",
    "• 47 random catalogue schemes: 79% (32%)",
    "• Cross-language: 100% (12%)",
    "\"No matching scheme\": 8/8 off-topic questions refused, 0/40 real questions refused.",
    "Every question, answer and miss is in evaluation/.",
], 17)

# 6. Next
s = prs.slides.add_slide(BLANK)
title(s, "What's next")
text(s, 0.6, 1.6, 12, 5, [
    "• Nightly refresh from official sources: fetch → compare fingerprints → embed only what changed → publish (the workflow is in the repo).",
    "• WhatsApp and phone (IVR) front end for people who can't type.",
    "• CSC-operator and helpline mode: save a family profile, get told when a new scheme fits.",
    "• Close the data gaps the real KCC questions exposed (diesel subsidy, state loan waivers), and report the searches nobody can answer back to departments.",
], 20)
text(s, 0.6, 6.3, 12, 0.6, "github.com/codebyAtharva09/SchemeSaathi", 16, BLUE)

prs.save(HERE / "SchemeSaathi_slides.pptx")
print("saved")
