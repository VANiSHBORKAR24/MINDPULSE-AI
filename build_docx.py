import os
import sys
import zipfile
from xml.sax.saxutils import escape

sys.path.insert(0, "/tmp/pptx_libs")
from PIL import Image

BASE = "/Users/vanishborkar/.gemini/antigravity/scratch/TalkGraph_AI"
SNAPS = os.path.join(BASE, "snapshots")
ASSETS = os.path.join(BASE, "assets")
TEMPLATE_DOCX = "/Users/vanishborkar/.gemini/antigravity/brain/9fd16844-5d49-4523-805d-cc5d1e0199c7/.user_uploaded/media_1797354814422_2a70e511.docx"
OUT_DOCX = os.path.join(BASE, "MindPulse_AI_Internship_Report.docx")

W_NS = (
    'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
    'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
    'xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" '
    'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
    'xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture"'
)

media_registry = []
_docpr_counter = 10


def register_image(src_path, alias_name):
    rid = f"rIdImg{len(media_registry) + 1}"
    target = f"media/{alias_name}"
    w_px, h_px = Image.open(src_path).size
    media_registry.append((rid, target, src_path, w_px, h_px))
    return rid, w_px, h_px


def run_xml(text, bold=False, italic=False, underline=False, size_pt=11.2, color="111827", font="Times New Roman"):
    sz = int(round(size_pt * 2))
    rpr = [f'<w:rFonts w:ascii="{font}" w:hAnsi="{font}" w:cs="{font}"/>',
           f'<w:color w:val="{color}"/>',
           f'<w:sz w:val="{sz}"/>', f'<w:szCs w:val="{sz}"/>']
    if bold:
        rpr.append("<w:b/>")
    if italic:
        rpr.append("<w:i/>")
    if underline:
        rpr.append('<w:u w:val="single"/>')
    return f'<w:r><w:rPr>{"".join(rpr)}</w:rPr><w:t xml:space="preserve">{escape(text)}</w:t></w:r>'


def p_xml(runs_list, align="left", before_pt=0, after_pt=5.5, line_mult=1.34, border_bottom=False, page_break_before=False):
    ppr = []
    if page_break_before:
        ppr.append("<w:pageBreakBefore/>")
    if border_bottom:
        ppr.append('<w:pBdr><w:bottom w:val="single" w:sz="12" w:space="4" w:color="1E3A8A"/></w:pBdr>')
    ppr.append(f'<w:spacing w:before="{int(before_pt * 20)}" w:after="{int(after_pt * 20)}" w:line="{int(240 * line_mult)}" w:lineRule="auto"/>')
    ppr.append(f'<w:jc w:val="{align}"/>')
    return f'<w:p><w:pPr>{"".join(ppr)}</w:pPr>{"".join(runs_list)}</w:p>'


def rich_p(segments, align="both", before_pt=0, after_pt=6.5, line_mult=1.36):
    runs = []
    for seg in segments:
        if isinstance(seg, str):
            runs.append(run_xml(seg))
        else:
            txt = seg[0]
            b = seg[1] if len(seg) > 1 else False
            it = seg[2] if len(seg) > 2 else False
            cd = seg[3] if len(seg) > 3 else False
            if cd:
                runs.append(run_xml(txt, bold=b, italic=it, size_pt=9.8, color="1E3A8A", font="Courier New"))
            else:
                runs.append(run_xml(txt, bold=b, italic=it))
    return p_xml(runs, align=align, before_pt=before_pt, after_pt=after_pt, line_mult=line_mult)


def formula_p(text):
    ppr = (
        '<w:pBdr><w:left w:val="single" w:sz="18" w:space="8" w:color="1E3A8A"/></w:pBdr>'
        '<w:shd w:val="clear" w:color="auto" w:fill="F8FAFC"/>'
        '<w:ind w:left="260" w:right="200"/>'
        '<w:spacing w:before="80" w:after="100" w:line="280" w:lineRule="auto"/>'
    )
    return f'<w:p><w:pPr>{ppr}</w:pPr>{run_xml(text, size_pt=10.0, color="0F172A", font="Courier New")}</w:p>'


def bullet_p(segments, ordered_prefix=None):
    prefix = f"{ordered_prefix} " if ordered_prefix else "•  "
    r_pre = run_xml(prefix, bold=True, color="1E3A8A")
    runs = [r_pre]
    for seg in segments:
        if isinstance(seg, str):
            runs.append(run_xml(seg))
        else:
            txt = seg[0]
            b = seg[1] if len(seg) > 1 else False
            it = seg[2] if len(seg) > 2 else False
            cd = seg[3] if len(seg) > 3 else False
            if cd:
                runs.append(run_xml(txt, bold=b, italic=it, size_pt=9.8, color="1E3A8A", font="Courier New"))
            else:
                runs.append(run_xml(txt, bold=b, italic=it))
    ppr = (
        '<w:ind w:left="420" w:hanging="220"/>'
        '<w:spacing w:before="20" w:after="85" w:line="315" w:lineRule="auto"/>'
        '<w:jc w:val="both"/>'
    )
    return f'<w:p><w:pPr>{ppr}</w:pPr>{"".join(runs)}</w:p>'


def chap_heading(title, page_break=True):
    return p_xml(
        [run_xml(title, bold=True, size_pt=14.5, color="1E3A8A")],
        align="left", before_pt=0, after_pt=9, line_mult=1.2,
        border_bottom=True, page_break_before=page_break
    )


def sub_heading(title, page_break=False):
    return p_xml(
        [run_xml(title, bold=True, size_pt=12.0, color="0F172A")],
        align="left", before_pt=9, after_pt=4, line_mult=1.2,
        page_break_before=page_break
    )


def img_run(img_tuple, width_in=None, height_in=None):
    global _docpr_counter
    rid, w_px, h_px = img_tuple
    if width_in is not None and height_in is None:
        height_in = width_in * (h_px / w_px)
    elif height_in is not None and width_in is None:
        width_in = height_in * (w_px / h_px)
    cx = int(round(width_in * 914400))
    cy = int(round(height_in * 914400))
    _docpr_counter += 1
    doc_id = _docpr_counter
    return (
        f'<w:r><w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0">'
        f'<wp:extent cx="{cx}" cy="{cy}"/><wp:effectExtent l="0" t="0" r="0" b="0"/>'
        f'<wp:docPr id="{doc_id}" name="Image{doc_id}"/>'
        f'<wp:cNvGraphicFramePr><a:graphicFrameLocks noChangeAspect="1"/></wp:cNvGraphicFramePr>'
        f'<a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
        f'<pic:pic><pic:nvPicPr><pic:cNvPr id="{doc_id}" name="Img{doc_id}"/><pic:cNvPicPr/></pic:nvPicPr>'
        f'<pic:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
        f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>'
        f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr>'
        f'</pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r>'
    )


def table_xml(rows_data, col_widths_twips, header_fill="EFF6FF", header_color="1E3A8A",
              border_color="CBD5E1", align_cols=None, toc_mode=False):
    borders = (
        '<w:tblBorders>'
        f'<w:top w:val="single" w:sz="4" w:space="0" w:color="{border_color}"/>'
        f'<w:bottom w:val="single" w:sz="6" w:space="0" w:color="{border_color}"/>'
        f'<w:insideH w:val="{"dotted" if toc_mode else "single"}" w:sz="4" w:space="0" w:color="{border_color}"/>'
        + ('' if toc_mode else f'<w:left w:val="single" w:sz="4" w:space="0" w:color="{border_color}"/>'
                               f'<w:right w:val="single" w:sz="4" w:space="0" w:color="{border_color}"/>'
                               f'<w:insideV w:val="single" w:sz="4" w:space="0" w:color="{border_color}"/>')
        + '</w:tblBorders>'
    )
    grid = "".join(f'<w:gridCol w:w="{w}"/>' for w in col_widths_twips)
    rows_xml = []
    for r_idx, row in enumerate(rows_data):
        is_hdr = (r_idx == 0)
        cells = []
        for c_idx, cell_val in enumerate(row):
            cw = col_widths_twips[c_idx]
            al = align_cols[c_idx] if align_cols else "left"
            shd = f'<w:shd w:val="clear" w:color="auto" w:fill="{header_fill}"/>' if (is_hdr and not toc_mode) else ""
            txt_col = header_color if is_hdr else "111827"
            bld = is_hdr or (toc_mode and c_idx == 1)
            sz = 11.0 if toc_mode else 9.6
            if isinstance(cell_val, list):
                p_inner = "".join(
                    run_xml(
                        s[0],
                        bold=s[1] if len(s) > 1 else bld,
                        size_pt=sz,
                        color=txt_col,
                        font="Courier New" if (len(s) > 2 and s[2]) else "Times New Roman",
                    )
                    for s in cell_val
                )
            else:
                p_inner = run_xml(str(cell_val), bold=bld, size_pt=sz, color=txt_col)
            cell_p = p_xml([p_inner], align=al, before_pt=2, after_pt=2, line_mult=1.18)
            cells.append(
                f'<w:tc><w:tcPr><w:tcW w:w="{cw}" w:type="dxa"/>{shd}'
                '<w:tcMar><w:top w:w="80" w:type="dxa"/><w:bottom w:w="80" w:type="dxa"/>'
                '<w:left w:w="100" w:type="dxa"/><w:right w:w="100" w:type="dxa"/></w:tcMar></w:tcPr>'
                f'{cell_p}</w:tc>'
            )
        rows_xml.append(f'<w:tr>{"".join(cells)}</w:tr>')
    return (
        f'<w:tbl><w:tblPr><w:tblW w:w="{sum(col_widths_twips)}" w:type="dxa"/>{borders}</w:tblPr>'
        f'<w:tblGrid>{grid}</w:tblGrid>{"".join(rows_xml)}</w:tbl>'
    )


def snapshot_card(img_tuple, caption, width_in=5.85, before_pt=3):
    return (
        '<w:tbl><w:tblPr><w:tblW w:w="9864" w:type="dxa"/><w:jc w:val="center"/>'
        '<w:tblBorders>'
        '<w:top w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>'
        '<w:left w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>'
        '<w:bottom w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>'
        '<w:right w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>'
        '</w:tblBorders></w:tblPr><w:tblGrid><w:gridCol w:w="9864"/></w:tblGrid>'
        '<w:tr><w:trPr><w:cantSplit/></w:trPr><w:tc><w:tcPr><w:tcW w:w="9864" w:type="dxa"/>'
        '<w:shd w:val="clear" w:color="auto" w:fill="F8FAFC"/>'
        '<w:tcMar><w:top w:w="75" w:type="dxa"/><w:bottom w:w="65" w:type="dxa"/>'
        '<w:left w:w="80" w:type="dxa"/><w:right w:w="80" w:type="dxa"/></w:tcMar></w:tcPr>'
        + p_xml([img_run(img_tuple, width_in=width_in)], align="center", before_pt=before_pt, after_pt=2.5, line_mult=1.0)
        + p_xml([run_xml(caption, bold=True, size_pt=9.2, color="1E293B")], align="center", before_pt=1, after_pt=2, line_mult=1.15)
        + '</w:tc></w:tr></w:tbl>'
    )


def sect_pr_xml(fmt="lowerRoman", start="1", is_final=False):
    # ISO A4 = 11906 x 16838 dxa; margins top=18mm(1021), left/right=18mm(1021), bottom=15mm(851)
    inner = (
        '<w:footerReference w:type="default" r:id="rIdFooterBook"/>'
        '<w:pgSz w:w="11906" w:h="16838"/>'
        '<w:pgMar w:top="1021" w:right="1021" w:bottom="851" w:left="1021" w:header="400" w:footer="425" w:gutter="0"/>'
        f'<w:pgNumType w:fmt="{fmt}" w:start="{start}"/>'
        '<w:cols w:space="720"/>'
    )
    if is_final:
        return f'<w:sectPr>{inner}</w:sectPr>'
    return f'<w:p><w:pPr><w:sectPr>{inner}</w:sectPr></w:pPr></w:p>'


im_aicte = register_image(os.path.join(ASSETS, "aicte_logo.png"), "aicte_logo.png")
im_idea = register_image(os.path.join(ASSETS, "idealab_logo.png"), "idealab_logo.png")
im_pair = register_image(os.path.join(ASSETS, "aicte_idealab_pair.png"), "aicte_idealab_pair.png")
im_lnct = register_image(os.path.join(ASSETS, "lnct_logo.png"), "lnct_logo.png")
im_arch = register_image(os.path.join(ASSETS, "fig5_architecture.png"), "fig5_architecture.png")

snaps = {
    k: register_image(os.path.join(SNAPS, fn), fn)
    for k, fn in [
        ("s1", "01_splash_screen.png"),
        ("s2", "02_lofi_canvas_mindmap.png"),
        ("s3", "03_autonomous_ai_agent.png"),
        ("s4", "04_biology_atlas_heart.png"),
        ("s5", "05_ai_classroom_teacher.png"),
        ("s6", "06_rag_knowledge_vault.png"),
        ("s7", "07_rainy_night_music_studio.png"),
        ("s8", "08_matcha_quiz_quests.png"),
        ("s9", "09_localhost_login_portal.png"),
        ("s10", "10_clean_paper_flowchart_notes.png"),
        ("s11", "11_rainy_cell_bio_atlas.png"),
        ("s12", "12_matcha_analytics_history.png"),
        ("s13", "13_lofi_hierarchy_pomo_bridge.png"),
    ]
}

body = []

# ---------------- PAGE i: TITLE PAGE ----------------
body.append(p_xml([run_xml("MINDPULSE AI: AUTONOMOUS AGENTIC VISUAL STUDY OS & MULTIMODAL RAG PLATFORM", bold=True, size_pt=16.5)], align="center", before_pt=2, after_pt=10, line_mult=1.28))
for line in [
    "INTERNSHIP PROJECT REPORT",
    "SUBMITTED IN THE PARTIAL FULFILLMENT FOR",
    "COMPLETION OF INTERNSHIP",
    "UNDER",
    "AICTE INTERNSHIP SCHEME",
    "IN",
    "SMARTFAB INTERNSHIP",
    "SUBMITTED TO",
    "AICTE IDEA LAB",
    "LNCT BHOPAL (M.P.)"
]:
    body.append(p_xml([run_xml(line, bold=True, size_pt=11.8)], align="center", before_pt=1, after_pt=2.5, line_mult=1.18))

body.append(p_xml([img_run(im_aicte, height_in=0.90), run_xml("      "), img_run(im_idea, height_in=0.92)], align="center", before_pt=9, after_pt=12, line_mult=1.0))

for line, sz, bld in [
    ("SUBMITTED BY", 11.8, True),
    ("VANISH BORKAR", 12.2, True),
    ("ENROLLMENT NO: 0103AL241440", 11.2, True),
    ("IDEA LAB STUDENT ID: IDEAL0336SAC292023", 11.2, True),
    ("UNDER THE GUIDANCE OF", 11.0, True),
    ("SIJU GEORGE", 11.8, True),
    ("ASSISTANT PROFESSOR", 11.0, True),
    ("AICTE IDEA LAB LNCT BHOPAL", 10.5, True),
]:
    body.append(p_xml([run_xml(line, bold=bld, size_pt=sz)], align="center", before_pt=1, after_pt=2.5, line_mult=1.2))

body.append(p_xml([img_run(im_lnct, height_in=0.94)], align="center", before_pt=8, after_pt=8, line_mult=1.0))
body.append(p_xml([run_xml("LAKSHMI NARAIN COLLEGE OF TECHNOLOGY", bold=True, size_pt=12)], align="center", before_pt=2, after_pt=2, line_mult=1.2))
body.append(p_xml([run_xml("BHOPAL (M.P.)", bold=True, size_pt=12)], align="center", before_pt=0, after_pt=4, line_mult=1.2))

# ---------------- PAGE ii: CERTIFICATE ----------------
cert_hdr = (
    '<w:tbl><w:tblPr><w:tblW w:w="9864" w:type="dxa"/>'
    '<w:tblBorders><w:bottom w:val="single" w:sz="16" w:space="0" w:color="111827"/></w:tblBorders>'
    '</w:tblPr><w:tblGrid><w:gridCol w:w="2050"/><w:gridCol w:w="5364"/><w:gridCol w:w="2450"/></w:tblGrid>'
    '<w:tr>'
    '<w:tc><w:tcPr><w:tcW w:w="2050" w:type="dxa"/><w:vAlign w:val="center"/></w:tcPr>'
    + p_xml([img_run(im_lnct, height_in=0.78)], align="left", before_pt=2, after_pt=6, line_mult=1.0)
    + '</w:tc>'
    '<w:tc><w:tcPr><w:tcW w:w="5364" w:type="dxa"/><w:vAlign w:val="center"/></w:tcPr>'
    + p_xml([run_xml("AICTE IDEA LAB LNCT", bold=True, size_pt=13)], align="center", before_pt=0, after_pt=2, line_mult=1.15)
    + p_xml([run_xml("BHOPAL (M.P.)", bold=True, size_pt=13)], align="center", before_pt=0, after_pt=4, line_mult=1.15)
    + '</w:tc>'
    '<w:tc><w:tcPr><w:tcW w:w="2450" w:type="dxa"/><w:vAlign w:val="center"/></w:tcPr>'
    + p_xml([img_run(im_pair, height_in=0.72)], align="right", before_pt=2, after_pt=6, line_mult=1.0)
    + '</w:tc></w:tr></w:tbl>'
)
body.append(p_xml([run_xml("", size_pt=1)], align="left", before_pt=0, after_pt=0, page_break_before=True))
body.append(cert_hdr)
body.append(p_xml([run_xml("CERTIFICATE", bold=True, underline=True, size_pt=15)], align="center", before_pt=22, after_pt=18, line_mult=1.2))
body.append(rich_p([
    "This is to certify that the dissertation entitled ",
    ("“MINDPULSE AI: AUTONOMOUS AGENTIC VISUAL STUDY OS & MULTIMODAL RAG PLATFORM”", True),
    ", the bonafide internship project work carried out independently by ",
    ("VANISH BORKAR (ENROLLMENT NO: 0103AL241440, IDEA LAB STUDENT ID: IDEAL0336SAC292023)", True),
    ", intern of ",
    ("SMARTFAB INTERNSHIP", True),
    " in ",
    ("“AICTE IDEA LAB LNCT BHOPAL”", True),
    " for the partial fulfillment of the requirement for completion of Internship and this project has not formed previously the basis for the award of any degree, diploma, associateship, fellowship or any other similar title according to our knowledge."
], align="both", before_pt=6, after_pt=40, line_mult=1.65))

sig_tbl = (
    '<w:tbl><w:tblPr><w:tblW w:w="9864" w:type="dxa"/></w:tblPr>'
    '<w:tblGrid><w:gridCol w:w="4932"/><w:gridCol w:w="4932"/></w:tblGrid>'
    '<w:tr>'
    '<w:tc><w:tcPr><w:tcW w:w="4932" w:type="dxa"/></w:tcPr>'
    + p_xml([run_xml("Guided By:", bold=True, size_pt=11.5)], align="left", after_pt=20)
    + p_xml([run_xml("Siju George", bold=True, size_pt=11.5)], align="left", after_pt=3)
    + p_xml([run_xml("Assistant Professor", size_pt=11.5)], align="left", after_pt=3)
    + p_xml([run_xml("AICTE IDEA Lab", size_pt=11.5)], align="left", after_pt=3)
    + p_xml([run_xml("LNCT, BHOPAL", size_pt=11.5)], align="left", after_pt=4)
    + '</w:tc>'
    '<w:tc><w:tcPr><w:tcW w:w="4932" w:type="dxa"/></w:tcPr>'
    + p_xml([run_xml("Approved By:", bold=True, size_pt=11.5)], align="right", after_pt=20)
    + p_xml([run_xml("Coordinator", bold=True, size_pt=11.5)], align="right", after_pt=3)
    + p_xml([run_xml("AICTE IDEA Lab", size_pt=11.5)], align="right", after_pt=3)
    + p_xml([run_xml("LNCT, BHOPAL", size_pt=11.5)], align="right", after_pt=4)
    + '</w:tc></w:tr></w:tbl>'
)
body.append(sig_tbl)

# ---------------- PAGE iii: TABLE OF CONTENTS ----------------
body.append(p_xml([run_xml("TABLE OF CONTENTS", bold=True, size_pt=15)], align="center", before_pt=0, after_pt=18, line_mult=1.2, page_break_before=True))
toc_rows = [
    ["Section / Chapter", "Pg. No."],
    [[("CERTIFICATE", True)], "ii"],
    [[("ABSTRACT", True)], "iv"],
    [[("Chapter 1: ", True), ("Introduction", False)], "1"],
    [[("Chapter 2: ", True), ("Literature Survey", False)], "3"],
    [[("Chapter 3: ", True), ("Problem Formulation", False)], "6"],
    [[("Chapter 4: ", True), ("Objectives of Proposed Work", False)], "7"],
    [[("Chapter 5: ", True), ("Project Design (Architecture, UI Specs & 12 Project Snapshots)", False)], "8"],
    [[("Chapter 6: ", True), ("Software Implementation, REST Backend & Verification", False)], "15"],
    [[("Chapter 7: ", True), ("Conclusion & Future Scope", False)], "19"],
    [[("References", True)], "20"],
]
body.append(table_xml(toc_rows, [8400, 1464], align_cols=["left", "right"], toc_mode=True))

# ---------------- PAGE iv: ABSTRACT ----------------
body.append(p_xml([run_xml("ABSTRACT", bold=True, size_pt=15)], align="center", before_pt=0, after_pt=14, line_mult=1.2, page_break_before=True))
body.append(rich_p([
    "Conventional digital study platforms and text-based Large Language Model (LLM) chatbots predominantly output linear, static paragraphs that induce cognitive overload, fail to visualize hierarchical conceptual relationships, and require learners to manually juggle separate applications for note-taking, flashcards, voice revision, diagrams, and focus tracking. To overcome these limitations, this internship project presents ",
    ("MindPulse AI", True),
    " — an autonomous, multi-modal, browser-native Visual Study Operating System paired with a zero-terminal localhost portal."
]))
body.append(rich_p([
    "At the core of MindPulse AI lies an ",
    ("Autonomous 7-Tool Study Agent", True),
    " modeled on the ReAct (Reasoning and Acting) paradigm. Given a high-level student goal in English, Hindi, or Hinglish (e.g., ",
    ('"Prepare me for Human Heart exam in 15 min with diagram, mind-map and quiz"', False, True),
    "), the agent autonomously plans and executes multi-step pipelines: inspecting persistent weak-spot memory, querying a client-side ",
    ("3-Layer Hybrid RAG Engine", True),
    " (local binary PDF/DOCX/Video extraction with TF-IDF vector scoring, optional Google Gemini 2.5 Flash reasoning, live Wikipedia/DuckDuckGo REST fallback, and 1-click Google/ChatGPT/Claude Paste-to-Teach bridging), rendering interactive HTML5 Canvas diagrams (Mind-Map, Flowchart, Hierarchy Tree, Step Timeline) with 2D collision relaxation, opening clickable SVG biological atlases, narrating lessons through an expressive ",
    ("Dual-Engine Neural Voice Synthesizer", True),
    " (Gemini 2.5 Flash Preview TTS + 6 multi-persona prosody speakers including Duo Podcast mode), starting a customizable Pomodoro timer, and administering adaptive MCQ quizzes."
]))
body.append(rich_p([
    "To eliminate command-line friction and sustain long-term student engagement, MindPulse AI integrates four atmospheric themes (Lofi Desk, Rainy Night, Matcha Cafe, and Clean Paper), a procedural 5-track Web Audio study music studio, gamified Daily Quests with XP rank progression, a Student Analytics & Saved History portal, and a compiled macOS 1-click launcher (",
    ("Start MindPulse AI.app", False, False, True),
    ") backed by SQLite PBKDF2 authentication on ",
    ("http://localhost:8765", False, False, True), "."
]))

# End Section 1 (Roman i–iv), Begin Section 2 (Arabic 1–20)
body.append(sect_pr_xml(fmt="lowerRoman", start="1", is_final=False))

# ---------------- CHAPTER 1: INTRODUCTION ----------------
body.append(chap_heading("Chapter 1: Introduction", page_break=False))
body.append(sub_heading("1.1 Background & Educational Context"))
body.append(rich_p([
    "Modern technical and medical education demands rapid comprehension of deeply interconnected concepts — spanning biological systems, operating system kernels, algorithms, and machine learning. Cognitive Load Theory (Sweller, 1988) and Dual-Coding Theory (Paivio, 1986) demonstrate that working memory processes verbal and spatial visual channels independently; learners retain up to 65% more transferable knowledge when structured explanations are paired simultaneously with spatial schemas (mind-maps, flowcharts, and interactive anatomical graphics) alongside active-recall self-testing."
]))
body.append(rich_p([
    "Despite the proliferation of generative Artificial Intelligence assistants in 2024–2026, mainstream student tools remain linear, text-only chat threads. A student preparing for an examination must manually prompt a chatbot for definitions, read unstructured prose paragraphs, switch to a whiteboarding application to sketch concepts, visit external websites for anatomical figures, assemble flashcards separately, run an external Pomodoro clock, and open another media player for ambient study music."
]))
body.append(sub_heading("1.2 Emergence of Agentic AI & Client-Side RAG"))
body.append(rich_p([
    "Contemporary AI engineering moves beyond passive single-turn prompting toward ",
    ("Agentic AI", True),
    " — goal-driven orchestrators equipped with memory inspection and deterministic software tools capable of planning multi-stage execution pipelines. Concurrently, ",
    ("Retrieval-Augmented Generation (RAG)", True),
    " grounds explanatory synthesis directly in student-uploaded syllabi, PDFs, DOCX handouts, and recorded lectures, preventing hallucinations while preserving privacy inside client-side memory."
]))
body.append(sub_heading("1.3 Overview of MindPulse AI"))
body.append(rich_p([
    "Developed under the SmartFab Internship at AICTE IDEA Lab, LNCT Bhopal, ",
    ("MindPulse AI", True),
    " unifies visual knowledge graph generation, hybrid document RAG, multilingual expressive tutoring, interactive STEM diagrams, gamified recall quests, and ambient focus audio inside one clean SPA (",
    ("index.html", False, False, True),
    ") paired seamlessly with a Python stdlib localhost backend (",
    ("server.py", False, False, True),
    ") and native macOS desktop app launcher (",
    ("Start MindPulse AI.app", False, False, True),
    ")."
]))

body.append(sub_heading("1.4 Key Architectural Pillars", page_break=True))
for hd, rest in [
    ("YouTube-Style Brand Launch & Multi-Theme Study Sanctuary:", " Opens with an animated neural-pulse SVG splash crest before transitioning into four atmospheric workspaces (Lofi Desk, Rainy Night, Matcha Cafe, Clean Paper, or custom wallpaper uploads) engineered to lower study fatigue."),
    ("Autonomous 7-Tool Study Agent:", " Interprets high-level goals in English, Hindi, or Hinglish and coordinates inspect_memory, search_rag_web, build_mindmap, open_bio_atlas, teach_voice, start_timer, and adaptive_quiz with live Thought/Observed cards."),
    ("Multi-Layout Spatial Canvas & Notes Generator:", " Converts topics or pasted transcripts into 2D relaxed Mind-Maps, Flowcharts, Trees, and Steps alongside divided Types sections, Pros/Cons tables, Flashcards, and print-ready study sheets."),
    ("Multilingual Expressive Voice & Procedural Music:", " Replaces flat OS speech with 6 distinct voice personas (Kabir, Zara, Duo Podcast, Nova, Riyan, Prof. Dev), optional Gemini 2.5 Flash 24kHz PCM WAV synthesis, and 5 Web Audio ambient tracks."),
    ("Zero-Terminal Localhost Portal:", " Double-clicking Start MindPulse AI.app launches a local SQLite server with PBKDF2 authentication cookies, saving XP streaks, weak spots, and mind-map history without terminal interaction.")
]:
    body.append(bullet_p([(hd, True), rest]))
body.append(sub_heading("1.5 System Subsystems & Scope Summary"))
subsys_rows = [
    ["Subsystem", "Primary Implementation", "Functional Responsibility in MindPulse AI"],
    [[("Autonomous Agent", True)], [("planAgentMission, runAgentMission", False, True)], "Goal parsing, 5-stage pipeline orchestration, weak-spot prioritization, live voice & quiz dispatch."],
    [[("Spatial Graph Engine", True)], [("layoutNodes, Canvas 2D", False, True)], "6-pass collision avoidance, bilateral tree spacing, haloed Bezier edges, 4 diagram views."],
    [[("3-Layer Hybrid RAG", True)], [("PDF.js, PKZIP XML, ragRetrieve", False, True)], "Client binary PDF/DOCX extraction, L2 TF-IDF cosine search, Wiki/DDG + External AI Bridge."],
    [[("Localhost Auth DB", True)], [("server.py, mindpulse_data.db", False, True)], "PBKDF2-HMAC-SHA256 student auth, 30-day session cookies, cross-session history/XP sync."]
]
body.append(table_xml(subsys_rows, [2100, 2700, 5064]))

# ---------------- CHAPTER 2: LITERATURE SURVEY ----------------
body.append(chap_heading("Chapter 2: Literature Survey", page_break=True))
body.append(sub_heading("2.1 Evolution of Visual Knowledge Mapping & Active Recall"))
body.append(rich_p([
    "Tony Buzan formalized radiant Mind Mapping as a non-linear structuring technique engaging hierarchical cues, edge labels, and color contrast. Meta-analyses across 55 experimental studies by Nesbit and Adesope (2006) confirmed that studying via concept maps produces statistically significant gains in knowledge retention and transfer compared to linear reading or unmapped summarization. Complementarily, Karpicke and Roediger (2008) established the Testing Effect, demonstrating that active retrieval practice consolidates long-term memory traces significantly more strongly than repeated passive textbook exposure."
]))
body.append(sub_heading("2.2 Retrieval-Augmented Generation (RAG) & Vector Grounding"))
body.append(rich_p([
    "Lewis et al. (2020) formulated RAG to ground neural responses in non-parametric passage stores, curbing hallucinated facts on syllabus-specific queries. In browser-native deployments where heavy neural embedding models would stall startup, sparse L2-normalized Term Frequency–Inverse Document Frequency (TF-IDF) cosine similarity achieves sub-millisecond retrieval over hundreds of textbook chunks directly in JavaScript memory:"
]))
body.append(formula_p("sim(q, d) = ( Sum w_{t,q} * w_{t,d} ) / ( ||q||_2 * ||d||_2 ),   where w_{t,d} = tf(t, d) * log( N / (1 + df(t)) )"))
body.append(rich_p([
    "Coupled with browser-native ",
    ("DecompressionStream", False, False, True),
    " binary PKZIP parsing, MindPulse AI eliminates mandatory cloud PDF uploads and API billing barriers while preserving full citation provenance to source filenames."
]))
body.append(sub_heading("2.3 Agentic Workflows (ReAct & Tool Orchestration)"))
body.append(rich_p([
    "Yao et al. (2023) demonstrated through the ReAct (Reasoning + Acting) paradigm that interleaving explicit reasoning traces with deterministic tool execution outperforms ungrounded generation on multi-step benchmarks. Applied to pedagogy, learners rarely benefit from isolated text replies; instead, effective coaching executes a structured loop spanning prerequisite memory lookup, visual diagramming, vernacular Hinglish audio synthesis, time-boxed Pomodoro concentration, and targeted weak-spot testing."
]))

body.append(sub_heading("2.4 Comparative Analysis of Existing Systems", page_break=True))
body.append(rich_p(["Table 2.1 evaluates traditional standalone concept-mapping applications, conversational LLM interfaces, and cloud notebook assistants alongside the proposed unified architecture across key academic dimensions."]))
comp_rows = [
    ["Feature / Capability", "Mind-Map Apps (XMind, Miro)", "AI Chatbots (ChatGPT / Gemini)", "Cloud Notebooks (NotebookLM)", "MindPulse AI (Proposed)"],
    [[("Autonomous Multi-Tool Agent", True)], "None (Manual node entry)", "Limited to chat replies", "Source Q&A only", [("7-Tool ReAct Agent + Weak-Spot Memory", True)]],
    [[("Visual Diagram Modes", True)], "Manual drag & drop", "Text / Mermaid only", "Static text guides", [("Auto Mind-Map, Flowchart, Tree, Steps + Bio SVG", True)]],
    [[("Hinglish & Vernacular Voice", True)], "None", "Text-only / generic TTS", "English Podcast mainly", [("EN / Hinglish / Hindi + 6 Speakers + Duo + Gemini TTS", True)]],
    [[("Document & Video RAG", True)], "None", "Cloud upload limits", "Cloud PDF upload", [("Local Browser TF-IDF PDF/DOCX/Video + Web + Gemini", True)]],
    [[("Retention & Study Ambiance", True)], "Blank grid canvas", "Plain white/dark UI", "Clean doc dashboard", [("4 Desk Wallpapers, 5 Web Audio Tracks, Quests & Quiz", True)]],
    [[("Offline / Localhost Use", True)], "Desktop install", "Always online", "Cloud account required", [("Single HTML5 + Localhost SQLite Launcher (.app)", True)]],
]
body.append(table_xml(comp_rows, [1850, 1780, 1880, 1780, 2574]))
body.append(sub_heading("2.5 Research Gaps Identified in Literature Survey"))
body.append(rich_p([
    "Our survey identifies four systemic gaps hindering mainstream educational tools: (1) severe fragmentation across note editors, diagramming utilities, speech synthesizers, and quiz trackers; (2) flat, robotic Text-to-Speech pronunciation in bilingual Hinglish contexts that induces listening fatigue; (3) stateless chat histories that fail to reinforce individual weak quiz concepts across future sessions; and (4) cloud-lock friction requiring server setups or constant paid subscriptions."
]))

body.append(sub_heading("2.6 Technology Review Summary", page_break=True))
for hd, rest in [
    ("HTML5 Canvas 2D Graphics Pipeline:", " Provides 60fps spring-interpolated pan/zoom transforms, rounded glassmorphic node cards, multi-pass contrast-halo Bezier curves, animated data-flow orbs, and instant PNG/Print export without heavy third-party DOM graph frameworks."),
    ("Web Compression Streams & Client PDF Rendering:", " Utilizes native W3C DecompressionStream('deflate' / 'deflate-raw') to inspect PKZIP headers and extract word/document.xml directly from Uint8Array buffers, paired seamlessly with Mozilla PDF.js (up to 150 pages per document)."),
    ("Expressive Hybrid Voice Synthesis:", " Evaluates available OS and browser speech engines through quantitative heuristic weighting (scoreVoice) alongside optional Gemini 2.5 Flash Preview 24kHz PCM-to-WAV neural audio generation and dual-host podcast scripting."),
    ("Zero-Asset Procedural Web Audio DSP:", " Synthesizes Lofi Rhodes jazz chord progressions (Cmaj7->Am7->Fmaj7->G6), 10 Hz binaural alpha pads, filtered brown-noise rainfall, wind chimes, and fireplace crackles purely via Web Audio nodes."),
    ("Localhost Persistence & Desktop Integration:", " Couples a zero-dependency Python ThreadingHTTPServer and relational SQLite database with a compiled macOS .app launcher so students launch directly into an authenticated localhost workspace with zero CLI commands.")
]:
    body.append(bullet_p([(hd, True), rest]))
body.append(sub_heading("2.7 Platform & Browser Technology Capability Matrix"))
cap_rows = [
    ["Web / Runtime API", "Client / Host Support", "Applied Engineering Role in MindPulse AI"],
    [[("CanvasRenderingContext2D", False, False, True)], "All modern Chromium / Safari", "High-DPI spatial rendering, smooth drag physics, curve hit-testing, PNG export."],
    [[("DecompressionStream", False, False, True)], "Chrome 80+ / Safari 16.4+", "In-memory binary PKZIP .docx decompression & raw PDF stream fallback."],
    [[("AudioContext / Web Audio", False, False, True)], "W3C Standard (Zero deps)", "Real-time oscillator synthesis, biquad filtering, gain envelopes & WAV decoding."],
    [[("Python sqlite3 + PBKDF2", False, False, True)], "Python 3.10+ Stdlib (macOS)", "Persistent localhost user accounts (120k SHA-256 rounds), history & XP state sync."]
]
body.append(table_xml(cap_rows, [2500, 2400, 4964]))

# ---------------- CHAPTER 3: PROBLEM FORMULATION ----------------
body.append(chap_heading("Chapter 3: Problem Formulation", page_break=True))
body.append(sub_heading("3.1 Problem Statement"))
body.append(rich_p([
    "Students studying dense STEM and Humanities curricula face high cognitive friction when converting raw textbooks, lecture PDFs, and video recordings into memorable exam-ready mental models. Existing conversational AI chatbots emit long, monolithic prose blocks that bypass visual encoding, lack interactive anatomical diagrams, lose record of concepts previously missed in practice quizzes, and trap bilingual learners inside flat robotic voice synthesis across fragmented single-purpose tabs."
]))
body.append(sub_heading("3.2 Specific Technical & Pedagogical Bottlenecks"))
for idx, (hd, rest) in enumerate([
    ("Passive Single-Turn Interaction:", " Standard chat interfaces stall waiting for manual follow-up prompts instead of executing a cohesive study pipeline (audit weak spots -> retrieve docs -> sketch visual map -> explain verbally -> administer targeted quiz)."),
    ("Spatial Overlap & Poor Contrast in Auto-Diagrams:", " Naive mind-map generators overlap sibling nodes over complex wallpapers and fail to cleanly classify Types, comparative Pros/Cons, and ordered procedural steps."),
    ("Robotic Monotone Voice Output:", " Default speech dispatchers select unnatural novelty voices (e.g., Fred, Rishi) without sentence pacing or Hinglish phonetic tuning, causing rapid learner fatigue."),
    ("Closed-End Unanswered Queries & Terminal Friction:", " Offline apps often dead-end on unindexed topics rather than bridging smoothly to external web/AI tools, while server-backed student portals frequently require manual CLI commands each time they are started.")
], start=1):
    body.append(bullet_p([(hd, True), rest], ordered_prefix=f"{idx}."))
body.append(sub_heading("3.3 Significance of Proposed Research Work"))
body.append(rich_p([
    "Resolving these bottlenecks inside a unified, client-resilient Study Operating System with a double-clickable localhost backend empowers learners across both offline laptops and connected labs to sustain consistent daily revision habits, convert complex syllabi into spatial diagrams instantaneously, and strengthen long-term examination recall."
]))

# ---------------- CHAPTER 4: OBJECTIVES ----------------
body.append(chap_heading("Chapter 4: Objectives of Proposed Work", page_break=True))
body.append(rich_p([
    "The primary objective of the ",
    ("MindPulse AI", True),
    " internship project is to engineer, integrate, and verify an autonomous, visually inviting, browser-native AI Study Operating System backed by seamless localhost persistence. The specific technical and educational objectives accomplished are:"
]))
for hd, rest in [
    ("Objective 1 — Autonomous 7-Tool Study Orchestrator:", " Build a ReAct-inspired planning engine parsing English, Hindi, and Hinglish goals across memory inspection, RAG/Web lookup, diagram creation, biological atlas inspection, voice coaching, Pomodoro scheduling, and adaptive quizzing."),
    ("Objective 2 — Collision-Free Multi-Layout Visual Engine:", " Implement a high-DPI HTML5 Canvas pipeline supporting Mind-Map, Flowchart, Tree, and Timeline modes via 6-pass 2D relaxation, contrast-halo branches, auto-divided Types summaries, and printable PDF study kits."),
    ("Objective 3 — Client-Side 3-Layer Hybrid RAG Vault:", " Construct browser-native PDF (up to 150 pages), binary DOCX, transcript, and video speech capture indexing using L2 TF-IDF cosine vectors alongside optional Gemini 2.5 Flash, Wikipedia/DuckDuckGo REST, and 1-click External AI Paste-to-Teach links."),
    ("Objective 4 — Interactive Biological SVG Labs:", " Author clickable anatomical SVG modules (Human Heart, Eukaryotic Cell, Human Brain, Photosynthesis) supporting individual organelle/chamber inspection, animated workflow demos, and 1-click canvas sync."),
    ("Objective 5 — Expressive Hinglish Voice & Ambient Music Studio:", " Develop heuristic neural voice ranking (6 personas + Duo Podcast + Gemini 24kHz PCM WAV TTS) paired with 5 zero-MP3 procedural Web Audio study soundscapes."),
    ("Objective 6 — Habit Retention & Zero-Terminal Localhost Portal:", " Integrate 4 switchable study wallpapers, Saved History & Analytics dashboards, XP Daily Quests, Weak-Topics Radar, and a compiled macOS .app launching server.py with SQLite PBKDF2 login.")
]:
    body.append(bullet_p([(hd, True), rest]))

# ---------------- CHAPTER 5: PROJECT DESIGN & 12 MULTI-WALLPAPER SNAPSHOTS ----------------
body.append(chap_heading("Chapter 5: Project Design & System Architecture", page_break=True))
body.append(sub_heading("5.1 High-Level Modular Architecture"))
body.append(rich_p([
    "MindPulse AI follows a decoupled, event-driven Single-Page Application (SPA) architecture organized into five modular layers above an animated wallpaper backdrop stack (",
    ("#studyWallpaper", False, False, True),
    " + ",
    ("#wallpaperWash", False, False, True),
    " + HTML5 ",
    ("<canvas>", False, False, True),
    ") and optionally synchronized with Python localhost persistence."
]))
body.append(snapshot_card(im_arch, "Figure 5.1: Layered Architecture of MindPulse AI Agentic Study Operating System", width_in=5.95))
body.append(sub_heading("5.2 UI Workspace Spatial Ergonomics & Multi-Theme Token System"))
body.append(rich_p([
    "At standard ",
    ("1440×900", False, False, True),
    " laptop viewports, floating glassmorphic toolbars keep over 75% of the canvas unobstructed above custom desk wallpapers. Table 5.1 documents the adaptive CSS custom-property palette across all four built-in visual themes so contrast and edge halos remain legible day or night."
]))
theme_rows = [
    ["Study Theme", "Backdrop Asset", "Accent / Wash", "Primary Ergonomic Use Case"],
    [[("Lofi Desk (Default)", True)], [("lofi_desk.jpg", False, False, True)], "#4f46e5 / Warm amber", "Golden-hour warm atmosphere ideal for afternoon reading & mind-mapping."],
    [[("Rainy Night (Dark)", True)], [("midnight_rain.jpg", False, False, True)], "#6366f1 / #0b0f19", "Low-glare night study mode paired cleanly with Web Audio Rain & Lofi tracks."],
    [[("Matcha Cafe", True)], [("matcha_morning.jpg", False, False, True)], "#059669 / Mint #eef5ef", "Refreshing morning study sanctuary for flashcards, quests, and analytics."],
    [[("Clean Paper", True)], "CSS Micro-Dot Grid", "#4f46e5 / Parchment", "Distraction-free dot-grid paper optimized for print PDFs and exam revision."]
]
body.append(table_xml(theme_rows, [2100, 2100, 1950, 3714]))

# Snapshot Page Pairs (Pages 9–14: 12 crisp full-width snapshots + commentary!)
snap_pages = [
    ("5.3 Live Project Snapshots — Brand Launch & Lofi Desk Mind-Map Canvas",
     snaps["s1"], "Snapshot 5.1: Animated YouTube-Style Brand Opening Splash Screen — Cosmic neural crest greeting",
     snaps["s2"], "Snapshot 5.2: Cozy Lofi Desk Wallpaper & Collision-Free Frosted Glass Mind-Map with Halo Curves",
     "Snapshot 5.1 shows the smooth SVG stroke-drawing launch splash crest displayed upon opening MindPulse AI. Snapshot 5.2 demonstrates the primary visual workspace over the illustrated golden-hour study desk, where frosted-glass nodes render cleanly via 2D spacing relaxation and adaptive contrast edge halos."),
    ("5.4 Live Project Snapshots — Autonomous AI Agent & Human Heart Atlas",
     snaps["s3"], "Snapshot 5.3: Autonomous 7-Tool AI Agent Executing Full Pipeline & Hinglish Voice Coaching (+40 XP)",
     snaps["s4"], "Snapshot 5.4: Interactive Biological SVG Atlas — Human Heart Anatomy Inspection & Working Demo",
     "Snapshot 5.3 illustrates the Autonomous Agent Cockpit completing a multi-step Hinglish mission (checking memory, generating concepts, preparing anatomical visuals, narrating intuition via Kabir voice, starting a 15-minute Pomodoro timer, and awarding quest XP). Snapshot 5.4 showcases clickable cardiac chambers alongside synchronized circulation steps."),
    ("5.5 Live Project Snapshots — AI Classroom Teacher & Hybrid RAG Vault",
     snaps["s5"], "Snapshot 5.5: Multilingual AI Classroom Teacher Whiteboard, 6 Expressive Speakers & Paste-to-Teach",
     snaps["s6"], "Snapshot 5.6: 3-Layer Client Hybrid RAG Vault (PDF/DOCX TF-IDF Vector Scoring & External AI Bridge)",
     "Snapshot 5.5 presents the structured Teacher Whiteboard featuring analogical explanations, exam bullet points, memory tricks, and voice persona switching. Snapshot 5.6 highlights client-side TF-IDF vector chunk retrieval (40% match) over uploaded lecture documents alongside 1-click Google, Gemini, ChatGPT, and Claude reference buttons."),
    ("5.6 Live Project Snapshots — Rainy Night Music Studio & Matcha Daily Quests",
     snaps["s7"], "Snapshot 5.7: Rainy Midnight Dark Theme Wallpaper & 5-Track Procedural Web Audio Music Studio",
     snaps["s8"], "Snapshot 5.8: Matcha Cafe Wallpaper, Lumi Daily Quests Checklist & Adaptive Quiz Drawer",
     "Snapshot 5.7 illustrates dark-mode legibility over the Rainy Night illustration while streaming real-time synthesized Lofi Chill Chords without external MP3 assets. Snapshot 5.8 switches seamlessly into the green Matcha Cafe aesthetic, highlighting Lumi Companion quest tracking (2/3 Quests) paired with interactive MCQ self-testing."),
    ("5.7 Live Project Snapshots — Clean Paper Study Kit & Dark Cell Biology Atlas",
     snaps["s10"], "Snapshot 5.9: Distraction-Free Clean Paper Dot-Grid Theme with Operating System Map & Structured Notes",
     snaps["s11"], "Snapshot 5.10: Rainy Night Dark-Mode Eukaryotic Cell Biology SVG Atlas (Mitochondria ATP Highlighted)",
     "Snapshot 5.9 demonstrates the high-contrast Clean Paper dot-grid theme designed for minimalist exam focus, displaying the live Operating System Mind-Map alongside auto-generated flowchart previews and structured Study Kit notes. Snapshot 5.10 showcases interactive dark-themed Eukaryotic Cell organelle inspection inside Biology Atlas."),
    ("5.8 Live Project Snapshots — Saved History Portal & Wallpaper Vibe Studio",
     snaps["s12"], "Snapshot 5.11: Matcha Theme Saved Study History Portal with One-Click Session Restoration Cards",
     snaps["s13"], "Snapshot 5.12: Interactive Student Study Vibe Switcher (4 Themes, Scene Clarity Slider & Custom Upload)",
     "Snapshot 5.11 displays the persistent Saved Study History dashboard (synchronized via localhost SQLite DB), allowing learners to restore prior concepts, notes, and flashcards instantaneously. Snapshot 5.12 exhibits the visual Study Vibe popover enabling instant switching across Lofi Desk, Rainy Night, Matcha Cafe, Clean Paper, and custom user backdrops.")
]

for sec_h, imA, capA, imB, capB, note in snap_pages:
    body.append(sub_heading(sec_h, page_break=True))
    body.append(snapshot_card(imA, capA, width_in=5.65))
    body.append(p_xml([run_xml("", size_pt=2)], before_pt=1, after_pt=2))
    body.append(snapshot_card(imB, capB, width_in=5.65))
    body.append(rich_p([note], before_pt=5, after_pt=4, line_mult=1.28))

# ---------------- CHAPTER 6: SOFTWARE IMPLEMENTATION ----------------
body.append(chap_heading("Chapter 6: Software Implementation", page_break=True))
body.append(sub_heading("6.1 Technology Stack & Zero-Terminal Localhost Architecture"))
body.append(rich_p([
    "MindPulse AI pairs client-side Web APIs (",
    ("HTML5 Canvas, SVG, Web Audio API, Web Speech API, DecompressionStream, and PDF.js", False, False, True),
    ") inside ", ("index.html", False, False, True),
    " with a lightweight Python stdlib server (", ("server.py", False, False, True),
    " + SQLite ", ("mindpulse_data.db", False, False, True),
    " on ", ("localhost:8765", False, False, True),
    ") and compiled macOS bundle (", ("Start MindPulse AI.app", False, False, True),
    ") so students authenticate without terminal commands."
]))
body.append(snapshot_card(snaps["s9"], "Figure 6.1: Localhost Student Login Portal with Persistent SQLite Sync & 1-Click Demo Sign-In", width_in=4.55))
rest_rows = [
    ["REST Endpoint", "Method", "Database Operation & Session Security Behavior (server.py)"],
    [[("/api/signup & /api/login", False, False, True)], [("POST", False, False, True)], "Salted PBKDF2-HMAC-SHA256 verification; issues 30-day HttpOnly; SameSite=Lax cookie."],
    [[("/api/demo-login", False, False, True)], [("POST", False, False, True)], "One-click instant authentication into seeded student profile (IDEAL0336SAC292023)."],
    [[("/api/me, /api/state, /api/history", False, False, True)], [("GET / POST", False, False, True)], "Restores XP, study streaks, Weak Topics, theme vibe, and up to 25 mind-map snapshots per user."]
]
body.append(table_xml(rest_rows, [2550, 1300, 6014]))

body.append(sub_heading("6.2 Autonomous 7-Tool ReAct Agent Implementation", page_break=True))
body.append(rich_p([
    "When ", ("runAgentMission(goal)", False, False, True), " triggers, ",
    ("planAgentMission(goal)", False, False, True),
    " evaluates the student's prompt, indexed RAG chunk arrays, and persistent Weak Topics (",
    ("mp_weak_topics", False, False, True),
    "). When a Google Gemini 2.5 Flash key is supplied, the agent solicits a structured JSON tool plan; otherwise, an offline rule-based Hinglish/English planner sequences up to seven tools cleanly:"
]))
for hd, rest in [
    ("inspect_memory & search_rag_web:", " Reads past quiz errors and local TF-IDF document scores before consulting Wikipedia REST v1 / DuckDuckGo APIs or rendering Google/Gemini/ChatGPT/Claude handoff links."),
    ("build_mindmap & open_bio_atlas:", " Builds collision-free canvas graphs alongside divided Types sections, Flashcards, and clickable anatomical Biology SVG views."),
    ("teach_voice, start_timer & adaptive_quiz:", " Delivers Hinglish or English audio explanations, initiates custom Pomodoro countdowns, and prioritizes missed concepts first in interactive MCQs.")
]:
    body.append(bullet_p([(hd, True), rest]))

body.append(sub_heading("6.3 Client-Side 3-Layer Hybrid RAG & Binary Document Parsing"))
body.append(rich_p([
    "In ", ("handleRagFiles()", False, False, True), ", uploaded ", (".pdf", False, False, True),
    " files parse via ", ("pdfjsLib", False, False, True), " (up to 150 pages) with native ",
    ("DecompressionStream('deflate')", False, False, True), " stream fallback. Uploaded ",
    (".docx", False, False, True), " archives traverse local PKZIP file headers directly inside ",
    ("Uint8Array", False, False, True), " buffers and inflate ", ("word/document.xml", False, False, True),
    " using ", ("DecompressionStream('deflate-raw')", False, False, True),
    ". Passages are segmented into overlapping 3-sentence windows preserving both Latin alphanumeric and Devanagari Unicode script (",
    ("\\u0900-\\u097f", False, False, True), ") for L2-normalized cosine scoring inside ",
    ("ragRetrieve()", False, False, True), "."
]))
body.append(sub_heading("6.4 2D Collision-Free Mind-Map Layout Algorithm"))
body.append(rich_p([
    ("layoutNodes()", False, False, True), " places primary branches bilaterally at ",
    ("±230px", False, False, True), ", recurses subtrees dynamically inward before viewport clipping, and runs 6 collision-relaxation passes enforcing minimum bounding spacing (",
    ("dx < 190 && dy < 56", False, False, True), "). During ", ("render()", False, False, True),
    ", curved Bezier edges draw beneath an adaptive halo stroke so diagrams stay sharp above any backdrop."
]))

body.append(sub_heading("6.5 Expressive Multilingual Voice Engine & Procedural Audio Studio", page_break=True))
body.append(rich_p([
    'To eliminate flat robotic TTS ("dead voice"), ', ("scoreVoice()", False, False, True),
    " evaluates every installed OS speech synthesizer across linguistic clarity, neural indicators, and locale match before splitting explanations at punctuation boundaries with dynamic pitch/rate modulation (",
    ("speakPhraseQueue", False, False, True),
    "). For users supplying a Gemini API key, ", ("speakWithGeminiTTS()", False, False, True),
    " fetches studio 24kHz PCM audio streams and wraps them inside valid RIFF WAV headers in browser memory."
]))
body.append(rich_p([
    "Simultaneously, the built-in ", ("Study Music Studio", True),
    " generates five continuous soundscapes strictly via Web Audio API oscillators, stereo detuned Rhodes pads, and filtered noise generators — guaranteeing zero bandwidth consumption during offline revision."
]))
audio_rows = [
    ["Audio Feature / Engine", "DSP / Scoring Parameter", "Auditory & Pedagogical Behavior"],
    [[("Browser Voice Ranker", True)], [("scoreVoice() (+345 vs -500)", False, False, True)], "Selects Google Hindi, Siri Tara/Aman; suppresses robotic Fred/Zarvox voices."],
    [[("Duo Podcast Banter", True)], "Alternating 2-host queue", "Splits complex lessons into lively conversational Hindi/English back-and-forth exchanges."],
    [[("Gemini Neural Audio", True)], "24kHz 16-bit PCM -> WAV", "Synthesizes natural warmth via Aoede, Puck, Kore, and Fenrir voices."],
    [[("Lofi Chill Chords", True)], [("Cmaj7->Am7->Fmaj7->G6", False, False, True)], "Warm filtered triangle/sine electric piano voicings promoting calm deep focus."],
    [[("Alpha, Rain, Forest, Fire", True)], "10 Hz binaural + Brown noise", "Custom biquad-filtered nature textures with adjustable gain slider (0%–100%)."]
]
body.append(table_xml(audio_rows, [2550, 2600, 4714]))

body.append(sub_heading("6.6 Verification & Automated Test Suite Results", page_break=True))
body.append(rich_p([
    "End-to-end validation combined Apple JavaScriptCore (", ("jsc", False, False, True),
    ") static syntax parsing, Headless Google Chrome DOM/visual checks (",
    ("1440×840 & 1440×900", False, False, True), "), and Python localhost HTTP/SQLite endpoint assertions:"
]))
ver_rows = [
    ["Test Module", "Verification Technique", "Observed Verification Outcome"],
    ["Core JavaScript Engine", "jsc full parse + Chrome console check", [("PASS — Zero syntax errors; zero runtime errors on load.", True)]],
    ["Localhost SQLite Portal", "Round-trip HTTP handler & DB assertions", [("PASS — Signup, login, /api/me, XP & history sync verified.", True)]],
    ["Autonomous 7-Tool Agent", "E2E Chrome run (Heart Exam / Black Holes)", [("PASS — All 5 visual stages observed & XP quests awarded.", True)]],
    ["External AI Paste Bridge", "Quantum Entanglement query + paste load", [("PASS — Generated Google/ChatGPT/Claude URLs & lesson.", True)]],
    ["Hinglish Voice Scoring", "System synthesizer rank + 24kHz WAV check", [("PASS — Neural voices ranked 345/335/330 above 80/flat.", True)]],
    ["Procedural Music Studio", "State transitions across all 5 Web Audio tracks", [("PASS — Verified Lofi, Alpha, Rain, Forest, Fire & volume gain.", True)]]
]
body.append(table_xml(ver_rows, [2500, 3450, 3914]))

body.append(sub_heading("6.7 Security, Privacy & Performance Benchmarks"))
for hd, rest in [
    ("Cryptographic Password Hardening:", " Localhost account creation hashes passwords via 120,000 iterations of PBKDF2-HMAC-SHA256 with 16-byte cryptographic per-user salts and constant-time digest comparison (hmac.compare_digest)."),
    ("Cookie & Offline Resilience:", " Sessions bind random URL-safe 256-bit tokens inside HttpOnly; SameSite=Lax cookies while keeping complete offline capability via localStorage parity when run standalone."),
    ("Footprint Efficiency:", " Core web client bundles cleanly into ~292 KB single-file HTML paired with compressed local study wallpaper assets, eliminating database administration or cloud latency.")
]:
    body.append(bullet_p([(hd, True), rest]))

# ---------------- CHAPTER 7: CONCLUSION & FUTURE SCOPE ----------------
body.append(chap_heading("Chapter 7: Conclusion & Future Scope", page_break=True))
body.append(sub_heading("7.1 Conclusion"))
body.append(rich_p([
    ("MindPulse AI", True),
    " demonstrates that an autonomous, visually compelling, emotionally supportive Study Operating System can execute cleanly in standard web browsers while offering optional one-click localhost database persistence without terminal setup. By unifying a 7-Tool ReAct orchestrator, collision-free multi-layout diagramming, interactive Biology anatomical SVGs, local PDF/DOCX/Video TF-IDF RAG, expressive English/Hinglish/Hindi voice coaching, ambient study music, and gamified mastery loops, the platform transforms isolated textbook reading into an active, high-retention workflow."
]))
body.append(sub_heading("7.2 Key Engineering Contributions"))
for pt in [
    "Eliminated tool fragmentation across notes, flowcharts, TTS readers, timers, and flashcard quizzes inside one responsive glassmorphic canvas.",
    'Resolved closed-end offline query failures through pre-filled external AI reference links paired directly with Paste-to-Teach whiteboard synthesis.',
    "Solved flat robotic Hinglish narration using intelligent voice-scoring heuristics, Duo Podcast dialogue framing, and Gemini 2.5 Flash Neural Audio support.",
    "Removed CLI barriers by bundling a compiled macOS 1-click app (Start MindPulse AI.app) driving a persistent SQLite student portal on http://localhost:8765."
]:
    body.append(bullet_p([pt]))
body.append(sub_heading("7.3 Future Scope & Roadmap"))
for hd, rest in [
    ("Offline In-Browser WebGPU Small Language Models:", " Integrating quantized WebLLM / Gemma inference directly inside Chromium WebGPU shaders for generative synthesis completely offline."),
    ("Real-Time Collaborative Classrooms:", " Extending localhost sync via optional WebSocket/Supabase channels for shared live concept maps and peer quiz leaderboards."),
    ("Cross-Subject SVG Simulation Labs & SM-2 PWA:", " Expanding Biology diagrams into interactive Physics ray optics and Computer Science sorting steppers packaged as an offline mobile PWA with SM-2 spaced repetition.")
]:
    body.append(bullet_p([(hd, True), rest]))
body.append(sub_heading("7.4 Alignment with AICTE IDEA Lab SmartFab Vision"))
body.append(rich_p([
    "Completed under the mentorship of ",
    ("Siju George (Assistant Professor, AICTE IDEA Lab, LNCT Bhopal)", True),
    ", this project reflects IDEA Lab's core mandate of practical, student-centric innovation — building deployable software engineering prototypes that elevate everyday learning accessibility and problem-solving confidence."
]))

# ---------------- REFERENCES ----------------
body.append(chap_heading("References", page_break=True))
refs = [
    "Lewis, P., Perez, E., Piktus, A., et al. (2020). Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks. Advances in Neural Information Processing Systems (NeurIPS 33), 9459–9474.",
    "Yao, S., Zhao, J., Yu, D., et al. (2023). ReAct: Synergizing Reasoning and Acting in Language Models. International Conference on Learning Representations (ICLR).",
    "Vaswani, A., Shazeer, N., Parmar, N., et al. (2017). Attention Is All You Need. Advances in Neural Information Processing Systems (NeurIPS 30).",
    "Nesbit, J. C., & Adesope, O. O. (2006). Learning With Concept and Knowledge Maps: A Meta-Analysis. Review of Educational Research, 76(3), 413–448.",
    "Karpicke, J. D., & Roediger, H. L. (2008). The Critical Importance of Retrieval for Learning. Science, 319(5865), 966–968.",
    "Paivio, A. (1986). Mental Representations: A Dual Coding Approach. Oxford University Press.",
    "Sweller, J. (1988). Cognitive Load During Problem Solving: Effects on Learning. Cognitive Science, 12(2), 257–285.",
    "Buzan, T., & Buzan, B. (1996). The Mind Map Book: How to Use Radiant Thinking to Maximize Your Brain's Untapped Potential. Plume.",
    "Google AI for Developers (2025). Gemini 2.5 Flash Text Generation & Native Text-to-Speech (TTS) API Documentation. https://ai.google.dev/",
    "MDN Web Docs / W3C Specifications (2025). HTML5 Canvas 2D Context, Web Audio API, Web Speech API, and Compression Streams API. https://developer.mozilla.org/",
    "Mozilla PDF.js Open Source Contributors (2025). PDF.js Client-Side Portable Document Format Renderer. https://mozilla.github.io/pdf.js/",
    "Wikimedia Foundation (2025). Wikipedia REST v1 & MediaWiki Action Query APIs. https://en.wikipedia.org/api/rest_v1/",
    "NIST Special Publication 800-132 (2010). Recommendation for Password-Based Key Derivation (PBKDF2-HMAC). National Institute of Standards and Technology.",
    "SQLite Consortium (2025). SQLite Relational Database Engine & Python sqlite3 Standard Library Interface. https://sqlite.org/docs.html"
]
for idx, ref in enumerate(refs, start=1):
    body.append(bullet_p([ref], ordered_prefix=f"{idx}."))

# Final Section 2 Properties (Arabic numbers starting at 1, centered bottom footer)
body.append(sect_pr_xml(fmt="decimal", start="1", is_final=True))

document_xml = f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<w:document {W_NS}><w:body>{"".join(body)}</w:body></w:document>'

footer_book_xml = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:ftr {W_NS}>
  <w:p>
    <w:pPr><w:jc w:val="center"/></w:pPr>
    <w:r><w:fldChar w:fldCharType="begin"/></w:r>
    <w:r><w:instrText xml:space="preserve"> PAGE \\* MERGEFORMAT </w:instrText></w:r>
    <w:r><w:fldChar w:fldCharType="separate"/></w:r>
    <w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/><w:sz w:val="21"/><w:color w:val="374151"/></w:rPr><w:t>1</w:t></w:r>
    <w:r><w:fldChar w:fldCharType="end"/></w:r>
  </w:p>
</w:ftr>'''

rels_items = [
    '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>',
    '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/settings" Target="settings.xml"/>',
    '<Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/webSettings" Target="webSettings.xml"/>',
    '<Relationship Id="rId4" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/fontTable" Target="fontTable.xml"/>',
    '<Relationship Id="rId5" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="theme/theme1.xml"/>',
    '<Relationship Id="rIdFooterBook" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer_book.xml"/>',
]
for rid, target, _, _, _ in media_registry:
    rels_items.append(
        f'<Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="{target}"/>'
    )
doc_rels_xml = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
    '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
    + "".join(rels_items)
    + "</Relationships>"
)

content_types_xml = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="png" ContentType="image/png"/>
  <Default Extension="jpeg" ContentType="image/jpeg"/>
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
  <Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
  <Override PartName="/word/settings.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.settings+xml"/>
  <Override PartName="/word/webSettings.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.webSettings+xml"/>
  <Override PartName="/word/fontTable.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.fontTable+xml"/>
  <Override PartName="/word/theme/theme1.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/>
  <Override PartName="/word/footer_book.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/>
</Types>"""

PRESERVE_PARTS = [
    "_rels/.rels",
    "word/styles.xml",
    "word/settings.xml",
    "word/webSettings.xml",
    "word/fontTable.xml",
    "word/theme/theme1.xml",
]

with zipfile.ZipFile(TEMPLATE_DOCX, "r") as zin, zipfile.ZipFile(OUT_DOCX, "w", compression=zipfile.ZIP_DEFLATED) as zout:
    for part in PRESERVE_PARTS:
        if part in zin.namelist():
            zout.writestr(part, zin.read(part))
    zout.writestr("[Content_Types].xml", content_types_xml.encode("utf-8"))
    zout.writestr("word/document.xml", document_xml.encode("utf-8"))
    zout.writestr("word/footer_book.xml", footer_book_xml.encode("utf-8"))
    zout.writestr("word/_rels/document.xml.rels", doc_rels_xml.encode("utf-8"))
    for _, target, src_path, _, _ in media_registry:
        zout.write(src_path, f"word/{target}")

print("Generated DOCX:", OUT_DOCX, os.path.getsize(OUT_DOCX), "bytes, embedded media:", len(media_registry))
