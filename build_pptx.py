import os, sys
sys.path.insert(0, "/tmp/pptx_libs")

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
from PIL import Image

BASE = "/Users/vanishborkar/.gemini/antigravity/scratch/TalkGraph_AI"
ASSETS = os.path.join(BASE, "assets")
VIS = "/Users/vanishborkar/.gemini/antigravity/brain/9fd16844-5d49-4523-805d-cc5d1e0199c7/scratch/ppt_visuals"
OUT_PPTX = os.path.join(BASE, "MindPulse_AI_Presentation.pptx")

# Human Editorial Studio Palette (No AI Neon Slop!)
PAPER = RGBColor(250, 248, 244)        # #FAF8F4 warm architectural paper
WHITE = RGBColor(255, 255, 255)        # #FFFFFF
SLATE_DARK = RGBColor(20, 26, 35)      # #141A23 keynote showcase contrast
SLATE_PANEL = RGBColor(38, 49, 66)     # #263142
INK = RGBColor(17, 24, 39)             # #111827 primary ink
MUTED = RGBColor(71, 85, 105)          # #475569 slate secondary
LIGHT_MUTED = RGBColor(148, 163, 184)  # #94A3B8
NAVY = RGBColor(27, 54, 93)            # #1B365D institutional navy
CORAL = RGBColor(194, 65, 12)          # #C2410C warm terracotta highlight
GREEN = RGBColor(4, 120, 87)           # #047857
HAIRLINE = RGBColor(226, 232, 240)     # #E2E8F0
SOFT_ROW = RGBColor(248, 250, 252)     # #F8FAFC

FONT = "Helvetica Neue"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank = prs.slide_layouts[6]


def vis(name):
    return os.path.join(VIS, name)


def asset(name):
    return os.path.join(ASSETS, name)


def add_bg(slide, color):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_rect(slide, x, y, w, h, fill_col=None, border_col=None, border_pt=0.75, rounded=False):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    s = slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
    if fill_col is not None:
        s.fill.solid()
        s.fill.fore_color.rgb = fill_col
    else:
        s.fill.background()
    if border_col is not None:
        s.line.color.rgb = border_col
        s.line.width = Pt(border_pt)
    else:
        s.line.fill.background()
    if rounded and hasattr(s, "adjustments") and len(s.adjustments) > 0:
        s.adjustments[0] = 0.04
    return s


def add_pic_fit(slide, img_path, x, y, w=None, h=None):
    im = Image.open(img_path)
    iw, ih = im.size
    aspect = iw / ih
    if w is not None and h is None:
        h = w / aspect
    elif h is not None and w is None:
        w = h * aspect
    slide.shapes.add_picture(img_path, Inches(x), Inches(y), width=Inches(w), height=Inches(h))
    return w, h


def add_text(slide, x, y, w, h, text, size=14, bold=False, color=INK, align=PP_ALIGN.LEFT):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.text = text
    p.alignment = align
    p.font.name = FONT
    p.font.size = Pt(size)
    p.font.bold = bold
    p.font.color.rgb = color
    return tb


def add_header(slide, section_tag, title, num, bg=PAPER, dark=False):
    add_bg(slide, bg)
    tag_col = LIGHT_MUTED if dark else CORAL
    title_col = WHITE if dark else INK
    rule_col = SLATE_PANEL if dark else HAIRLINE
    foot_col = LIGHT_MUTED if dark else MUTED

    add_text(slide, 0.60, 0.30, 8.5, 0.24, section_tag.upper(), size=9.5, bold=True, color=tag_col)
    add_text(slide, 11.4, 0.30, 1.33, 0.24, f"{num:02d} / 10", size=9.5, bold=True, color=foot_col, align=PP_ALIGN.RIGHT)
    add_text(slide, 0.60, 0.56, 12.13, 0.50, title, size=24, bold=True, color=title_col)
    add_rect(slide, 0.60, 1.13, 12.133, 0.015, fill_col=rule_col)

    add_rect(slide, 0.60, 7.04, 12.133, 0.012, fill_col=rule_col)
    add_text(slide, 0.60, 7.11, 9.0, 0.24,
             "MindPulse AI  |  Vanish Borkar (IDEAL0336SAC292023)  |  SmartFab Internship",
             size=9, color=foot_col)
    add_text(slide, 9.7, 7.11, 3.03, 0.24,
             "AICTE IDEA Lab, LNCT Bhopal",
             size=9, bold=True, color=foot_col, align=PP_ALIGN.RIGHT)


# ==============================================================================
# SLIDE 1: EDITORIAL COVER WITH OFFICIAL INSTITUTE LOGOS & LAYERED PRODUCT VIEW
# ==============================================================================
s1 = prs.slides.add_slide(blank)
add_bg(s1, PAPER)
add_rect(s1, 0, 0, 13.333, 0.08, fill_col=NAVY)

add_pic_fit(s1, asset("lnct_logo.png"), 0.60, 0.25, h=0.74)
add_text(s1, 1.50, 0.38, 8.8, 0.24, "AICTE INTERNSHIP SCHEME  •  SMARTFAB INTERNSHIP", size=10, bold=True, color=CORAL)
add_text(s1, 1.50, 0.63, 8.8, 0.28, "AICTE IDEA Lab  |  Lakshmi Narain College of Technology, Bhopal (M.P.)", size=12, bold=True, color=NAVY)
add_pic_fit(s1, asset("aicte_idealab_pair.png"), 11.40, 0.28, h=0.66)
add_rect(s1, 0.60, 1.12, 12.133, 0.018, fill_col=HAIRLINE)

add_text(s1, 0.60, 1.48, 5.4, 0.25, "INTERNSHIP PROJECT PRESENTATION", size=10, bold=True, color=NAVY)
add_text(s1, 0.60, 1.82, 5.5, 0.72, "MindPulse AI", size=44, bold=True, color=INK)
add_text(s1, 0.60, 2.64, 5.45, 0.80,
         "Autonomous Agentic Visual Study OS & Multimodal RAG Platform",
         size=17.5, bold=True, color=CORAL)
add_rect(s1, 0.60, 3.56, 1.1, 0.04, fill_col=NAVY)

add_rect(s1, 0.60, 3.86, 5.45, 2.75, fill_col=WHITE, border_col=HAIRLINE, border_pt=1.0, rounded=True)
creds = [
    ("Submitted By", "Vanish Borkar"),
    ("IDEA Lab ID", "IDEAL0336SAC292023"),
    ("Guided By", "Siju George (AICTE IDEA Lab)"),
    ("Deployment", "http://localhost:8765 (Zero-Terminal App)"),
    ("Core Stack", "7-Tool ReAct Agent • Hybrid RAG • Hinglish TTS")
]
for idx, (k, v) in enumerate(creds):
    ry = 4.00 + idx * 0.50
    add_text(s1, 0.85, ry, 1.45, 0.26, k.upper(), size=9.2, bold=True, color=MUTED)
    add_text(s1, 2.35, ry - 0.02, 3.55, 0.34, v, size=11.5, bold=(idx < 3), color=NAVY if idx == 1 else INK)
    if idx < len(creds) - 1:
        add_rect(s1, 0.85, ry + 0.39, 4.95, 0.01, fill_col=HAIRLINE)

add_pic_fit(s1, vis("frame_02_canvas.png"), 6.32, 1.42, w=6.42)
add_pic_fit(s1, vis("frame_09_login.png"), 8.85, 4.44, w=3.92)


# ==============================================================================
# SLIDE 2: MOTIVATION & LEARNING GAP
# ==============================================================================
s2 = prs.slides.add_slide(blank)
add_header(s2, "01 • Motivation & Research Gap", "Why Linear AI Chatbots Fall Short for Deep Learning", 2, bg=PAPER)

add_pic_fit(s2, vis("vis_slide2_gap.png"), 0.60, 1.34, w=7.10)

insights = [
    ("01", "Passive Walls of Linear Text",
     "Conventional chatbots output undifferentiated paragraphs, forcing students to mentally convert prose into concepts while missing spatial recall cues."),
    ("02", "Fragmented 5-Tool Switching",
     "Learners manually juggle separate apps for notes, flowcharts, text-to-speech, Pomodoro timing, and quiz revision — breaking deep focus."),
    ("03", "Dead Voice & Zero Mistake Loop",
     "Default OS speech sounds robotic in bilingual Hinglish, and stateless chats forget which MCQ topics a student missed yesterday.")
]
for idx, (num, head, desc) in enumerate(insights):
    yy = 1.44 + idx * 1.80
    add_rect(s2, 8.00, yy, 0.44, 0.36, fill_col=NAVY if idx != 1 else CORAL, rounded=True)
    add_text(s2, 8.00, yy + 0.06, 0.44, 0.25, num, size=11, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    add_text(s2, 8.56, yy + 0.02, 4.15, 0.32, head, size=15, bold=True, color=INK)
    add_text(s2, 8.00, yy + 0.48, 4.72, 1.05, desc, size=11.5, color=MUTED)
    if idx < 2:
        add_rect(s2, 8.00, yy + 1.62, 4.72, 0.012, fill_col=HAIRLINE)


# ==============================================================================
# SLIDE 3: SYSTEM ARCHITECTURE BLUEPRINT + KEY METRICS
# ==============================================================================
s3 = prs.slides.add_slide(blank)
add_header(s3, "02 • System Architecture", "Client-First Visual Engine With Zero-Terminal Localhost DB", 3, bg=WHITE)

add_pic_fit(s3, vis("vis_slide3_arch.png"), 0.60, 1.34, w=12.133)

stats = [
    ("0", "Mandatory Cloud Servers", "Runs offline in Chrome + local SQLite"),
    ("7 Tools", "Autonomous Agent Orchestrator", "Plans end-to-end study flows from one goal"),
    ("4 Modes", "2D Anti-Overlap Diagrams", "Mind-Map, Flowchart, Hierarchy Tree & Steps"),
    ("localhost:8765", "Zero-Terminal App Launch", "Double-click .app opens with saved login")
]
for i, (big, title, sub) in enumerate(stats):
    xx = 0.60 + i * 3.08
    add_text(s3, xx, 5.62, 2.85, 0.52, big, size=25, bold=True, color=NAVY if i % 2 == 0 else CORAL)
    add_text(s3, xx, 6.18, 2.85, 0.28, title, size=12, bold=True, color=INK)
    add_text(s3, xx, 6.46, 2.85, 0.40, sub, size=10, color=MUTED)
    if i < 3:
        add_rect(s3, xx + 2.95, 5.66, 0.015, 1.15, fill_col=HAIRLINE)


# ==============================================================================
# SLIDE 4: WORKSPACE SHOWCASE (STUDIO DARK SLATE BREAK)
# ==============================================================================
s4 = prs.slides.add_slide(blank)
add_header(s4, "03 • Interactive Workspace", "Cozy Study Sanctuary Meets Collision-Free Spatial Canvas", 4, bg=SLATE_DARK, dark=True)

add_pic_fit(s4, vis("frame_02_canvas_dark.png"), 0.58, 1.36, w=8.32)

callouts = [
    ("1", "Clutter-Free Studio Header", "Single floating bar keeps 75%+ of the screen open for diagrams and calm focus."),
    ("2", "Contrast-Halo Bezier Graph", "Soft glowing paths and 6-pass relaxed cards remain crisp over detailed artwork."),
    ("3", "3 Custom Desk Wallpapers", "Switch seamlessly between Lofi Desk, Rainy Night, and Matcha Cafe modes."),
    ("4", "Live Quests, XP & Streak", "Auto-tracks daily milestones and weak spots without intrusive popups.")
]
for idx, (tag, hd, bd) in enumerate(callouts):
    yy = 1.44 + idx * 1.35
    add_rect(s4, 9.15, yy, 0.36, 0.36, fill_col=CORAL, rounded=True)
    add_text(s4, 9.15, yy + 0.06, 0.36, 0.24, tag, size=11, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    add_text(s4, 9.64, yy + 0.03, 3.10, 0.30, hd, size=13.5, bold=True, color=WHITE)
    add_text(s4, 9.64, yy + 0.38, 3.10, 0.78, bd, size=10.8, color=LIGHT_MUTED)


# ==============================================================================
# SLIDE 5: AUTONOMOUS 7-TOOL REACT STUDY AGENT
# ==============================================================================
s5 = prs.slides.add_slide(blank)
add_header(s5, "04 • Core Innovation", "Autonomous 7-Tool ReAct Study Agent", 5, bg=PAPER)

add_pic_fit(s5, vis("vis_slide5_agent.png"), 0.60, 1.28, w=12.133)

add_rect(s5, 0.60, 3.24, 6.40, 3.60, fill_col=WHITE, border_col=HAIRLINE, border_pt=1.0, rounded=True)
add_text(s5, 0.86, 3.44, 5.88, 0.28, "HOW THE AGENT ORCHESTRATES A COMPLETE SESSION", size=10.5, bold=True, color=NAVY)
agent_pts = [
    ("Dual ReAct Planning", "Uses Gemini 2.5 JSON tool planning when connected, or falls back to a deterministic EN/Hindi/Hinglish planner completely offline."),
    ("Live Observation Timeline", "Every executed tool emits a transparent status card showing vector matches, diagram counts, biology readiness, and Hinglish voice briefs."),
    ("Weak-Spot Memory Loop", "Reads saved quiz mistakes (Weak Topics Radar) and moves missed concepts to the front of the active-recall test automatically.")
]
for i, (t, d) in enumerate(agent_pts):
    yy = 3.86 + i * 0.96
    add_text(s5, 0.86, yy, 5.88, 0.24, t, size=12.5, bold=True, color=CORAL if i == 1 else INK)
    add_text(s5, 0.86, yy + 0.26, 5.88, 0.60, d, size=10.8, color=MUTED)

add_pic_fit(s5, vis("frame_03_agent.png"), 7.25, 3.24, w=5.48)


# ==============================================================================
# SLIDE 6: HYBRID RAG & ZERO-DEAD-END EXTERNAL BRIDGE
# ==============================================================================
s6 = prs.slides.add_slide(blank)
add_header(s6, "05 • Knowledge Grounding", "3-Layer Hybrid RAG Vault & External AI Bridge", 6, bg=PAPER)

add_pic_fit(s6, vis("frame_06_rag.png"), 0.60, 1.38, w=6.82)
add_text(s6, 0.62, 6.08, 6.78, 0.72,
         "Client-side TF-IDF vector chunking pairs uploaded PDF/DOCX/Video lectures with Wikipedia/DuckDuckGo REST retrieval and pre-filled external AI handoff buttons.",
         size=11, color=MUTED)

add_pic_fit(s6, vis("vis_slide6_rag.png"), 7.66, 1.38, w=5.07)


# ==============================================================================
# SLIDE 7: INTERACTIVE BIOLOGY ATLAS & 2D RELAXATION GEOMETRY
# ==============================================================================
s7 = prs.slides.add_slide(blank)
add_header(s7, "06 • Visual STEM Lab", "Interactive Biology SVG Atlases & 2D Layout Geometry", 7, bg=WHITE)

add_pic_fit(s7, vis("frame_04_bio.png"), 0.60, 1.36, w=7.10)
add_text(s7, 0.62, 6.22, 7.06, 0.62,
         "Clickable SVG organs (Human Heart, Cell Structure, Brain, Photosynthesis) support animated circulation demos and 1-click Mind-Map synchronization.",
         size=11, color=MUTED)

add_pic_fit(s7, vis("vis_slide7_math.png"), 7.92, 1.36, w=4.81)

add_rect(s7, 7.92, 3.96, 4.81, 2.86, fill_col=PAPER, border_col=HAIRLINE, border_pt=1.0, rounded=True)
add_text(s7, 8.16, 4.14, 4.35, 0.25, "ENGINE HIGHLIGHTS", size=10, bold=True, color=NAVY)
bio_pts = [
    ("Bilateral Subtree Bounds", "Level-1 concepts anchor ±230px; deep branches tuck automatically before viewport edges."),
    ("6-Pass Collision Separation", "Enforces dx >= 190px and dy >= 56px spacing across dense multi-level graphs."),
    ("Step-by-Step Working Mode", "Sequentially glows anatomical SVG parts while syncing bullet notes & flashcards.")
]
for i, (h, b) in enumerate(bio_pts):
    yy = 4.48 + i * 0.76
    add_text(s7, 8.16, yy, 4.35, 0.22, h, size=11.5, bold=True, color=CORAL if i == 1 else INK)
    add_text(s7, 8.16, yy + 0.23, 4.35, 0.45, b, size=10, color=MUTED)


# ==============================================================================
# SLIDE 8: EXPRESSIVE HINGLISH VOICE & WEB AUDIO STUDIO
# ==============================================================================
s8 = prs.slides.add_slide(blank)
add_header(s8, "07 • Multimodal Audio", "Solving 'Dead Voice' in Hinglish & Procedural Study Music", 8, bg=PAPER)

add_pic_fit(s8, vis("frame_05_teacher.png"), 0.95, 1.24, w=4.82)
add_pic_fit(s8, vis("frame_07_music.png"), 7.56, 1.24, w=4.82)
add_pic_fit(s8, vis("vis_slide8_audio.png"), 0.60, 4.54, w=12.133)


# ==============================================================================
# SLIDE 9: LOCALHOST LOGIN, HABIT RETENTION & VERIFICATION MATRIX
# ==============================================================================
s9 = prs.slides.add_slide(blank)
add_header(s9, "08 • Retention & Verification", "Localhost Auth Portal, Lumi Quests & Automated Test Suite", 9, bg=WHITE)

add_pic_fit(s9, vis("frame_09_login.png"), 0.60, 1.32, w=4.00)
add_pic_fit(s9, vis("frame_08_quiz.png"), 0.60, 4.18, w=4.00)

rows, cols = 7, 3
tbl_shape = s9.shapes.add_table(rows, cols, Inches(4.85), Inches(1.32), Inches(7.88), Inches(3.82))
tbl = tbl_shape.table
tbl.columns[0].width = Inches(2.25)
tbl.columns[1].width = Inches(3.75)
tbl.columns[2].width = Inches(1.88)

headers = ["Verified Module", "Scope & Technique Executed", "Outcome"]
test_rows = [
    ["Core JS & UI Render", "macOS jsc function parse + Chrome 1440x900 startup", "PASS (0 Errors)"],
    ["Localhost SQLite Auth", "PBKDF2 login, signup, cookie /api/me, XP & history sync", "PASS (All Endpoints)"],
    ["Autonomous 7-Tool Agent", "Heart Exam & Black Holes Hinglish 5-stage execution", "PASS (All Observed)"],
    ["External AI & Paste", "Google/ChatGPT/Claude handoff + Whiteboard synthesis", "PASS (3 Nodes + Steps)"],
    ["Hinglish Voice Heuristic", "scoreVoice Google Hindi (345) / Tara (335) vs Rishi (80)", "PASS (Top Ranked)"],
    ["Web Audio Music Studio", "Procedural Lofi, Alpha, Rain, Forest, Fire & gain", "PASS (5 Tracks Live)"]
]
for c_i, h in enumerate(headers):
    cell = tbl.cell(0, c_i)
    cell.fill.solid(); cell.fill.fore_color.rgb = NAVY
    p = cell.text_frame.paragraphs[0]
    p.text = h; p.font.name = FONT; p.font.size = Pt(11); p.font.bold = True; p.font.color.rgb = WHITE

for r_i, row_vals in enumerate(test_rows, start=1):
    for c_i, val in enumerate(row_vals):
        cell = tbl.cell(r_i, c_i)
        cell.fill.solid(); cell.fill.fore_color.rgb = SOFT_ROW if r_i % 2 else WHITE
        p = cell.text_frame.paragraphs[0]
        p.text = val; p.font.name = FONT; p.font.size = Pt(10.2)
        p.font.bold = (c_i == 0 or c_i == 2)
        p.font.color.rgb = GREEN if c_i == 2 else (NAVY if c_i == 0 else INK)

add_rect(s9, 4.85, 5.34, 7.88, 1.50, fill_col=PAPER, border_col=HAIRLINE, border_pt=1.0, rounded=True)
add_text(s9, 5.10, 5.50, 7.38, 0.24, "ZERO-TERMINAL DESKTOP EXPERIENCE", size=10.5, bold=True, color=CORAL)
add_text(s9, 5.10, 5.80, 7.38, 0.90,
         "Double-clicking Start MindPulse AI.app silently starts Python server.py (:8765), saves accounts & Mind-Map history inside mindpulse_data.db, and opens Chrome directly with remembered 30-day session cookies.",
         size=11, color=INK)


# ==============================================================================
# SLIDE 10: FUTURE ROADMAP & CLOSING STUDIO CARD
# ==============================================================================
s10 = prs.slides.add_slide(blank)
add_bg(s10, SLATE_DARK)
add_rect(s10, 0, 0, 13.333, 0.08, fill_col=CORAL)

add_text(s10, 0.65, 0.55, 6.2, 0.25, "09 • CONCLUSION & FUTURE SCOPE", size=10, bold=True, color=CORAL)
add_text(s10, 0.65, 0.90, 6.3, 1.25, "Think Visual.\nLearn Autonomously.", size=36, bold=True, color=WHITE)

roadmap = [
    ("Phase 01", "Offline WebGPU SLMs", "Run quantized Gemma / WebLLM inside Chrome with zero external API reliance."),
    ("Phase 02", "Collaborative Classrooms", "Real-time shared mind-map rooms & peer quiz leaderboards across campus."),
    ("Phase 03", "SM-2 Mobile PWA", "Installable progressive web app with spaced-repetition weak-topic reminders."),
    ("Phase 04", "Physics & CS SVG Labs", "Interactive optics ray diagrams, logic gates & sorting algorithm steppers.")
]
for i, (ph, t, d) in enumerate(roadmap):
    yy = 2.48 + i * 1.05
    add_rect(s10, 0.65, yy, 1.05, 0.34, fill_col=SLATE_PANEL, rounded=True)
    add_text(s10, 0.65, yy + 0.06, 1.05, 0.22, ph, size=10.5, bold=True, color=LIGHT_MUTED, align=PP_ALIGN.CENTER)
    add_text(s10, 1.85, yy + 0.02, 5.05, 0.26, t, size=13.5, bold=True, color=WHITE)
    add_text(s10, 1.85, yy + 0.32, 5.05, 0.55, d, size=10.5, color=LIGHT_MUTED)

# Clean White Institutional & Credentials Card on Right
add_rect(s10, 7.20, 0.82, 5.50, 5.72, fill_col=WHITE, rounded=True)
add_pic_fit(s10, asset("lnct_logo.png"), 7.55, 1.12, h=0.82)
add_pic_fit(s10, asset("aicte_idealab_pair.png"), 10.10, 1.16, h=0.72)
add_rect(s10, 7.55, 2.15, 4.80, 0.015, fill_col=HAIRLINE)

add_text(s10, 7.55, 2.38, 4.80, 0.24, "PROJECT & INTERN CREDENTIALS", size=10, bold=True, color=CORAL)
details = [
    ("Project", "MindPulse AI — Visual Study OS"),
    ("Intern Name", "Vanish Borkar"),
    ("IDEA Lab ID", "IDEAL0336SAC292023"),
    ("Guided By", "Siju George"),
    ("Program", "AICTE SmartFab Internship"),
    ("Institution", "AICTE IDEA Lab, LNCT Bhopal (M.P.)")
]
for idx, (k, v) in enumerate(details):
    yy = 2.70 + idx * 0.38
    add_text(s10, 7.55, yy, 1.35, 0.26, k, size=10.8, bold=True, color=MUTED)
    add_text(s10, 8.95, yy, 3.40, 0.26, v, size=11.2, bold=(idx < 4), color=INK)

add_rect(s10, 7.55, 5.12, 4.80, 1.10, fill_col=PAPER, border_col=HAIRLINE, border_pt=1.0, rounded=True)
add_text(s10, 7.75, 5.26, 4.40, 0.24, "LOCALHOST LAUNCH & DELIVERABLES", size=9.5, bold=True, color=NAVY)
add_text(s10, 7.75, 5.54, 4.40, 0.56,
         "Start MindPulse AI.app -> http://localhost:8765\nReport PDF • 10-Slide PPTX • Live Demo MOV",
         size=11, color=INK)

add_text(s10, 0.65, 6.92, 12.0, 0.28,
         "Thank you for your time — ready for Live Localhost Demonstration & Q&A.",
         size=11, bold=True, color=LIGHT_MUTED)

prs.save(OUT_PPTX)
print("Saved Editorial PPTX:", OUT_PPTX, os.path.getsize(OUT_PPTX), "bytes, Slides:", len(prs.slides))
