import os
import subprocess

BASE = "/Users/vanishborkar/.gemini/antigravity/scratch/TalkGraph_AI"
SNAPS = os.path.join(BASE, "snapshots")
ASSETS = os.path.join(BASE, "assets")
HTML_OUT = "/tmp/_mindpulse_report_src.html"
PDF_OUT = os.path.join(BASE, "MindPulse_AI_Internship_Report.pdf")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

css = """
@page {
  size: A4;
  margin: 18mm 18mm 15mm 18mm;
}
* { box-sizing: border-box; }
body {
  font-family: 'Times New Roman', Georgia, serif;
  color: #111827;
  line-height: 1.50;
  font-size: 11.2pt;
  margin: 0;
  padding: 0;
}
.page-break {
  page-break-after: always;
  break-after: page;
  position: relative;
  height: 260mm;
  padding-bottom: 11mm;
}
.last-page {
  position: relative;
  height: 260mm;
  padding-bottom: 11mm;
}
.roman-foot, .num-foot {
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  margin: 0;
  text-align: center;
  font-size: 10.5pt;
  color: #374151;
}

.cover {
  text-align: center;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  height: 260mm;
  padding-top: 4mm;
  padding-bottom: 13mm;
}
.cover h1 {
  font-size: 17pt;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.3px;
  line-height: 1.35;
  margin: 0 0 10pt 0;
}
.cover-sub {
  font-size: 11.8pt;
  font-weight: 700;
  line-height: 1.58;
  text-transform: uppercase;
}
.emblem-row {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 28px;
  margin: 10pt 0 4pt 0;
}
.logo-img {
  object-fit: contain;
  display: inline-block;
  vertical-align: middle;
}

.cert-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 2.5px solid #111;
  padding-bottom: 10pt;
  margin-bottom: 20pt;
}
.cert-body {
  font-size: 12pt;
  line-height: 1.85;
  text-align: justify;
  margin: 16pt 0 42pt 0;
}
.sig-row {
  display: flex;
  justify-content: space-between;
  margin-top: 44pt;
  font-size: 11.5pt;
}

h2.center-title {
  text-align: center;
  font-size: 15pt;
  text-transform: uppercase;
  text-decoration: underline;
  margin: 0 0 16pt 0;
}
h2.chap-title {
  font-size: 14.5pt;
  font-weight: 700;
  color: #1e3a8a;
  border-bottom: 1.8px solid #1e3a8a;
  padding-bottom: 4pt;
  margin: 0 0 10pt 0;
}
h3 {
  font-size: 11.8pt;
  font-weight: 700;
  color: #0f172a;
  margin: 10pt 0 4pt 0;
}
p {
  text-align: justify;
  margin: 0 0 7pt 0;
}
code {
  font-family: 'Courier New', monospace;
  font-size: 9.4pt;
  background: #f1f5f9;
  padding: 1pt 3pt;
  border-radius: 3pt;
}
ul, ol {
  margin: 4pt 0 8pt 18pt;
  padding: 0;
}
li { margin-bottom: 3.5pt; text-align: justify; }

table.toc-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 11.2pt;
  margin-top: 10pt;
}
table.toc-table th, table.toc-table td {
  padding: 7.5pt 4pt;
  border-bottom: 1px dotted #94a3b8;
}
table.toc-table td.pg { text-align: right; font-weight: 700; width: 60pt; }

table.data-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 9.4pt;
  margin: 7pt 0 9pt 0;
}
table.data-table th, table.data-table td {
  border: 1px solid #cbd5e1;
  padding: 5pt 6.5pt;
  text-align: left;
  vertical-align: top;
}
table.data-table th {
  background: #eff6ff;
  color: #1e3a8a;
  font-weight: 700;
}

.fig-stack {
  display: flex;
  flex-direction: column;
  gap: 8pt;
  margin: 4pt 0 7pt 0;
}
.fig-card {
  width: 156mm;
  margin: 0 auto;
  border: 1px solid #cbd5e1;
  border-radius: 6pt;
  padding: 4.5pt;
  background: #f8fafc;
  text-align: center;
  break-inside: avoid;
}
.fig-card img {
  width: 100%;
  max-height: 88mm;
  object-fit: contain;
  height: auto;
  border-radius: 4pt;
  border: 1px solid #e2e8f0;
  display: block;
}
.fig-cap {
  font-size: 9pt;
  color: #1e293b;
  margin-top: 4pt;
  font-weight: 700;
}
.arch-box {
  border: 1px solid #cbd5e1;
  border-radius: 8pt;
  padding: 9pt;
  background: #f8fafc;
  margin: 7pt 0 10pt 0;
  text-align: center;
}
.formula-box {
  background: #f8fafc;
  border-left: 3.5px solid #1e3a8a;
  padding: 6pt 10pt;
  margin: 6pt 0 8pt 0;
  font-family: 'Courier New', monospace;
  font-size: 9.6pt;
  color: #0f172a;
}
"""


def snap_uri(name):
    return "file://" + os.path.join(SNAPS, name)


def asset_uri(name):
    return "file://" + os.path.join(ASSETS, name)


html_doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<title>MindPulse AI — Internship Project Report</title>
<style>{css}</style>
</head>
<body>

<!-- PAGE i: TITLE PAGE -->
<section class="page-break cover">
  <div>
    <h1>MINDPULSE AI: AUTONOMOUS AGENTIC VISUAL STUDY OS &amp; MULTIMODAL RAG PLATFORM</h1>
    <div class="cover-sub">
      INTERNSHIP PROJECT REPORT<br/>
      SUBMITTED IN THE PARTIAL FULFILLMENT FOR<br/>
      COMPLETION OF INTERNSHIP<br/>
      UNDER<br/>
      AICTE INTERNSHIP SCHEME<br/>
      IN<br/>
      SmartFab Internship<br/>
      SUBMITTED TO<br/>
      AICTE IDEA LAB<br/>
      LNCT BHOPAL (M.P.)
    </div>
    <div class="emblem-row">
      <img class="logo-img" src="{asset_uri('aicte_logo.png')}" alt="AICTE Logo" style="height: 66pt;"/>
      <img class="logo-img" src="{asset_uri('idealab_logo.png')}" alt="AICTE IDEA Lab Logo" style="height: 68pt;"/>
    </div>
  </div>

  <div>
    <div class="cover-sub" style="margin-bottom: 6pt;">
      SUBMITTED BY<br/>
      VANISH BORKAR<br/>
      ENROLLMENT NO: 0103AL241440<br/>
      IDEA LAB STUDENT ID: IDEAL0336SAC292023<br/>
      <span style="font-size:11pt; font-weight:600;">UNDER THE GUIDANCE OF</span><br/>
      <span style="font-size:11.5pt; font-weight:700;">SIJU GEORGE</span><br/>
      <span style="font-size:11pt; font-weight:700;">ASSISTANT PROFESSOR</span><br/>
      <span style="font-size:10.5pt;">AICTE IDEA LAB LNCT BHOPAL</span>
    </div>
    <div style="margin: 5pt auto;">
      <img class="logo-img" src="{asset_uri('lnct_logo.png')}" alt="LNCT Bhopal Logo" style="height: 68pt;"/>
    </div>
    <div class="cover-sub" style="margin-top: 5pt;">
      LAKSHMI NARAIN COLLEGE OF TECHNOLOGY<br/>
      BHOPAL (M.P.)
    </div>
    <div class="roman-foot">i</div>
  </div>
</section>

<!-- PAGE ii: CERTIFICATE -->
<section class="page-break">
  <div class="cert-header">
    <img class="logo-img" src="{asset_uri('lnct_logo.png')}" alt="LNCT Logo" style="height: 58pt;"/>
    <div style="text-align:center; font-weight:800; font-size:13pt;">AICTE IDEA LAB LNCT<br/>BHOPAL (M.P.)</div>
    <img class="logo-img" src="{asset_uri('aicte_idealab_pair.png')}" alt="AICTE IDEA Lab Logo" style="height: 54pt;"/>
  </div>

  <h2 class="center-title">CERTIFICATE</h2>

  <div class="cert-body">
    This is to certify that the dissertation entitled <strong>“MINDPULSE AI: AUTONOMOUS AGENTIC VISUAL STUDY OS &amp; MULTIMODAL RAG PLATFORM”</strong>, the bonafide internship project work carried out independently by <strong>VANISH BORKAR (ENROLLMENT NO: 0103AL241440, IDEA LAB STUDENT ID: IDEAL0336SAC292023)</strong>, intern of <strong>SMARTFAB INTERNSHIP</strong> in <strong>“AICTE IDEA LAB LNCT BHOPAL”</strong> for the partial fulfillment of the requirement for completion of Internship and this project has not formed previously the basis for the award of any degree, diploma, associateship, fellowship or any other similar title according to our knowledge.
  </div>

  <div class="sig-row">
    <div>
      <strong>Guided By:</strong><br/><br/>
      <strong>Siju George</strong><br/>
      Assistant Professor<br/>
      AICTE IDEA Lab<br/>
      LNCT, BHOPAL
    </div>
    <div style="text-align:right;">
      <strong>Approved By:</strong><br/><br/>
      Coordinator<br/>
      AICTE IDEA Lab<br/>
      LNCT, BHOPAL
    </div>
  </div>
  <div class="roman-foot">ii</div>
</section>

<!-- PAGE iii: TABLE OF CONTENTS -->
<section class="page-break">
  <h2 class="center-title" style="text-decoration:none;">TABLE OF CONTENTS</h2>
  <table class="toc-table">
    <thead>
      <tr><th style="text-align:left;">Section / Chapter</th><th style="text-align:right;">Pg. No.</th></tr>
    </thead>
    <tbody>
      <tr><td><strong>CERTIFICATE</strong></td><td class="pg">ii</td></tr>
      <tr><td><strong>ABSTRACT</strong></td><td class="pg">iv</td></tr>
      <tr><td><strong>Chapter 1:</strong> Introduction</td><td class="pg">1</td></tr>
      <tr><td><strong>Chapter 2:</strong> Literature Survey</td><td class="pg">3</td></tr>
      <tr><td><strong>Chapter 3:</strong> Problem Formulation</td><td class="pg">6</td></tr>
      <tr><td><strong>Chapter 4:</strong> Objectives of Proposed Work</td><td class="pg">7</td></tr>
      <tr><td><strong>Chapter 5:</strong> Project Design (Architecture, UI Specs &amp; 12 Project Snapshots)</td><td class="pg">8</td></tr>
      <tr><td><strong>Chapter 6:</strong> Software Implementation, REST Backend &amp; Verification</td><td class="pg">15</td></tr>
      <tr><td><strong>Chapter 7:</strong> Conclusion &amp; Future Scope</td><td class="pg">19</td></tr>
      <tr><td><strong>References</strong></td><td class="pg">20</td></tr>
    </tbody>
  </table>
  <div class="roman-foot">iii</div>
</section>

<!-- PAGE iv: ABSTRACT -->
<section class="page-break">
  <h2 class="center-title" style="text-decoration:none;">Abstract</h2>
  <p>
    Conventional digital study platforms and text-based Large Language Model (LLM) chatbots predominantly output linear, static paragraphs that induce cognitive overload, fail to visualize hierarchical conceptual relationships, and require learners to manually juggle separate applications for note-taking, flashcards, voice revision, diagrams, and focus tracking. To overcome these limitations, this internship project presents <strong>MindPulse AI</strong> — an autonomous, multi-modal, browser-native Visual Study Operating System paired with a zero-terminal localhost portal.
  </p>
  <p>
    At the core of MindPulse AI lies an <strong>Autonomous 7-Tool Study Agent</strong> modeled on the ReAct (Reasoning and Acting) paradigm. Given a high-level student goal in English, Hindi, or Hinglish (e.g., <em>"Prepare me for Human Heart exam in 15 min with diagram, mind-map and quiz"</em>), the agent autonomously plans and executes multi-step pipelines: inspecting persistent weak-spot memory, querying a client-side <strong>3-Layer Hybrid RAG Engine</strong> (local binary PDF/DOCX/Video extraction with TF-IDF vector scoring, optional Google Gemini 2.5 Flash reasoning, live Wikipedia/DuckDuckGo REST fallback, and 1-click Google/ChatGPT/Claude Paste-to-Teach bridging), rendering interactive HTML5 Canvas diagrams (Mind-Map, Flowchart, Hierarchy Tree, Step Timeline) with 2D collision relaxation, opening clickable SVG biological atlases, narrating lessons through an expressive <strong>Dual-Engine Neural Voice Synthesizer</strong> (Gemini 2.5 Flash Preview TTS + 6 multi-persona prosody speakers including Duo Podcast mode), starting a customizable Pomodoro timer, and administering adaptive MCQ quizzes.
  </p>
  <p>
    To eliminate command-line friction and sustain long-term student engagement, MindPulse AI integrates four atmospheric themes (<em>Lofi Desk</em>, <em>Rainy Night</em>, <em>Matcha Cafe</em>, and <em>Clean Paper</em>), a procedural 5-track Web Audio study music studio, gamified Daily Quests with XP rank progression, a Student Analytics &amp; Saved History portal, and a compiled macOS 1-click launcher (<code>Start MindPulse AI.app</code>) backed by SQLite PBKDF2 authentication on <code>http://localhost:8765</code>.
  </p>
  <div class="roman-foot">iv</div>
</section>

<!-- CHAPTER 1: INTRODUCTION (2 FULL PAGES <= 3 LIMIT) -->
<section class="page-break">
  <h2 class="chap-title">Chapter 1: Introduction</h2>
  <h3>1.1 Background &amp; Educational Context</h3>
  <p>
    Modern technical and medical education demands rapid comprehension of deeply interconnected concepts — spanning biological systems, operating system kernels, algorithms, and machine learning. Cognitive Load Theory (Sweller, 1988) and Dual-Coding Theory (Paivio, 1986) demonstrate that working memory processes verbal and spatial visual channels independently; learners retain up to 65% more transferable knowledge when structured explanations are paired simultaneously with spatial schemas (mind-maps, flowcharts, and interactive anatomical graphics) alongside active-recall self-testing.
  </p>
  <p>
    Despite the proliferation of generative Artificial Intelligence assistants in 2024–2026, mainstream student tools remain linear, text-only chat threads. A student preparing for an examination must manually prompt a chatbot for definitions, read unstructured prose paragraphs, switch to a whiteboarding application to sketch concepts, visit external websites for anatomical figures, assemble flashcards separately, run an external Pomodoro clock, and open another media player for ambient study music.
  </p>

  <h3>1.2 Emergence of Agentic AI &amp; Client-Side RAG</h3>
  <p>
    Contemporary AI engineering moves beyond passive single-turn prompting toward <strong>Agentic AI</strong> — goal-driven orchestrators equipped with memory inspection and deterministic software tools capable of planning multi-stage execution pipelines. Concurrently, <strong>Retrieval-Augmented Generation (RAG)</strong> grounds explanatory synthesis directly in student-uploaded syllabi, PDFs, DOCX handouts, and recorded lectures, preventing hallucinations while preserving privacy inside client-side memory.
  </p>

  <h3>1.3 Overview of MindPulse AI</h3>
  <p>
    Developed under the SmartFab Internship at AICTE IDEA Lab, LNCT Bhopal, <strong>MindPulse AI</strong> unifies visual knowledge graph generation, hybrid document RAG, multilingual expressive tutoring, interactive STEM diagrams, gamified recall quests, and ambient focus audio inside one clean SPA (<code>index.html</code>) paired seamlessly with a Python stdlib localhost backend (<code>server.py</code>) and native macOS desktop app launcher (<code>Start MindPulse AI.app</code>).
  </p>
  <div class="num-foot">1</div>
</section>

<section class="page-break">
  <h3>1.4 Key Architectural Pillars</h3>
  <ul>
    <li><strong>YouTube-Style Brand Launch &amp; Multi-Theme Study Sanctuary:</strong> Opens with an animated neural-pulse SVG splash crest before transitioning into four atmospheric workspaces (<em>Lofi Desk</em>, <em>Rainy Night</em>, <em>Matcha Cafe</em>, <em>Clean Paper</em>, or custom wallpaper uploads) engineered to lower study fatigue.</li>
    <li><strong>Autonomous 7-Tool Study Agent:</strong> Interprets high-level goals in English, Hindi, or Hinglish and coordinates <code>inspect_memory</code>, <code>search_rag_web</code>, <code>build_mindmap</code>, <code>open_bio_atlas</code>, <code>teach_voice</code>, <code>start_timer</code>, and <code>adaptive_quiz</code> with live Thought/Observed cards.</li>
    <li><strong>Multi-Layout Spatial Canvas &amp; Notes Generator:</strong> Converts topics or pasted transcripts into 2D relaxed Mind-Maps, Flowcharts, Trees, and Steps alongside divided <em>Types</em> sections, Pros/Cons tables, Flashcards, and print-ready study sheets.</li>
    <li><strong>Multilingual Expressive Voice &amp; Procedural Music:</strong> Replaces flat OS speech with 6 distinct voice personas (<em>Kabir</em>, <em>Zara</em>, <em>Duo Podcast</em>, <em>Nova</em>, <em>Riyan</em>, <em>Prof. Dev</em>), optional Gemini 2.5 Flash 24kHz PCM WAV synthesis, and 5 Web Audio ambient tracks.</li>
    <li><strong>Zero-Terminal Localhost Portal:</strong> Double-clicking <code>Start MindPulse AI.app</code> launches a local SQLite server with PBKDF2 authentication cookies, saving XP streaks, weak spots, and mind-map history without terminal interaction.</li>
  </ul>

  <h3>1.5 System Subsystems &amp; Scope Summary</h3>
  <table class="data-table">
    <thead>
      <tr>
        <th style="width:24%;">Subsystem</th>
        <th style="width:30%;">Primary Implementation</th>
        <th>Functional Responsibility in MindPulse AI</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Autonomous Agent</strong></td>
        <td><code>planAgentMission</code>, <code>runAgentMission</code></td>
        <td>Goal parsing, 5-stage pipeline orchestration, weak-spot prioritization, live voice &amp; quiz dispatch.</td>
      </tr>
      <tr>
        <td><strong>Spatial Graph Engine</strong></td>
        <td><code>layoutNodes</code>, Canvas 2D renderer</td>
        <td>6-pass collision avoidance, bilateral tree spacing, haloed Bezier edges, 4 diagram views.</td>
      </tr>
      <tr>
        <td><strong>3-Layer Hybrid RAG</strong></td>
        <td><code>PDF.js</code>, PKZIP XML, <code>ragRetrieve</code></td>
        <td>Client binary PDF/DOCX extraction, L2 TF-IDF cosine search, Wiki/DDG + External AI Bridge.</td>
      </tr>
      <tr>
        <td><strong>Localhost Auth DB</strong></td>
        <td><code>server.py</code>, <code>mindpulse_data.db</code></td>
        <td>PBKDF2-HMAC-SHA256 student auth, 30-day session cookies, cross-session history/XP sync.</td>
      </tr>
    </tbody>
  </table>
  <div class="num-foot">2</div>
</section>

<!-- CHAPTER 2: LITERATURE SURVEY (3 FULL PAGES <= 5 LIMIT) -->
<section class="page-break">
  <h2 class="chap-title">Chapter 2: Literature Survey</h2>
  <h3>2.1 Evolution of Visual Knowledge Mapping &amp; Active Recall</h3>
  <p>
    Tony Buzan formalized radiant Mind Mapping as a non-linear structuring technique engaging hierarchical cues, edge labels, and color contrast. Meta-analyses across 55 experimental studies by Nesbit and Adesope (2006) confirmed that studying via concept maps produces statistically significant gains in knowledge retention and transfer compared to linear reading or unmapped summarization. Complementarily, Karpicke and Roediger (2008) established the Testing Effect, demonstrating that active retrieval practice consolidates long-term memory traces significantly more strongly than repeated passive textbook exposure.
  </p>

  <h3>2.2 Retrieval-Augmented Generation (RAG) &amp; Vector Grounding</h3>
  <p>
    Lewis et al. (2020) formulated RAG to ground neural responses in non-parametric passage stores, curbing hallucinated facts on syllabus-specific queries. In browser-native deployments where heavy neural embedding models would stall startup, sparse L2-normalized Term Frequency–Inverse Document Frequency (TF-IDF) cosine similarity achieves sub-millisecond retrieval over hundreds of textbook chunks directly in JavaScript memory:
  </p>
  <div class="formula-box">
    sim(q, d) = ( &Sigma; w<sub>t,q</sub> &middot; w<sub>t,d</sub> ) / ( ||q||<sub>2</sub> &middot; ||d||<sub>2</sub> ),&nbsp;&nbsp; where w<sub>t,d</sub> = tf(t, d) &middot; log( N / (1 + df(t)) )
  </div>
  <p>
    Coupled with browser-native <code>DecompressionStream</code> binary PKZIP parsing, MindPulse AI eliminates mandatory cloud PDF uploads and API billing barriers while preserving full citation provenance to source filenames.
  </p>

  <h3>2.3 Agentic Workflows (ReAct &amp; Tool Orchestration)</h3>
  <p>
    Yao et al. (2023) demonstrated through the ReAct (Reasoning + Acting) paradigm that interleaving explicit reasoning traces with deterministic tool execution outperforms ungrounded generation on multi-step benchmarks. Applied to pedagogy, learners rarely benefit from isolated text replies; instead, effective coaching executes a structured loop spanning prerequisite memory lookup, visual diagramming, vernacular Hinglish audio synthesis, time-boxed Pomodoro concentration, and targeted weak-spot testing.
  </p>
  <div class="num-foot">3</div>
</section>

<section class="page-break">
  <h3>2.4 Comparative Analysis of Existing Systems</h3>
  <p>
    Table 2.1 evaluates traditional standalone concept-mapping applications, conversational LLM interfaces, and cloud notebook assistants alongside the proposed unified architecture across key academic dimensions.
  </p>
  <table class="data-table">
    <thead>
      <tr>
        <th>Feature / Capability</th>
        <th>Traditional Mind-Map Tools (XMind, Miro)</th>
        <th>Standard AI Chatbots (ChatGPT / Gemini Web)</th>
        <th>Cloud Notebook Tools (NotebookLM)</th>
        <th>MindPulse AI (Proposed System)</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Autonomous Multi-Tool Agent</strong></td>
        <td>None (Manual node entry)</td>
        <td>Limited to chat replies</td>
        <td>Source Q&amp;A only</td>
        <td><strong>7-Tool ReAct Agent Pipeline + Weak-Spot Memory</strong></td>
      </tr>
      <tr>
        <td><strong>Visual Diagram Modes</strong></td>
        <td>Manual drag &amp; drop</td>
        <td>Text / Mermaid only</td>
        <td>Static text guides</td>
        <td><strong>Auto Mind-Map, Flowchart, Tree, Steps + Bio SVG Atlas</strong></td>
      </tr>
      <tr>
        <td><strong>Hinglish &amp; Vernacular Voice</strong></td>
        <td>None</td>
        <td>Text-only / generic TTS</td>
        <td>English Podcast mainly</td>
        <td><strong>EN / Hinglish / Hindi + 6 Speakers + Duo Podcast + Gemini TTS</strong></td>
      </tr>
      <tr>
        <td><strong>Document &amp; Video RAG</strong></td>
        <td>None</td>
        <td>Cloud upload limits</td>
        <td>Cloud PDF/Audio upload</td>
        <td><strong>Local Browser TF-IDF PDF/DOCX/Video + Web + Gemini</strong></td>
      </tr>
      <tr>
        <td><strong>Retention &amp; Study Ambiance</strong></td>
        <td>Blank grid canvas</td>
        <td>Plain white/dark chat UI</td>
        <td>Clean doc dashboard</td>
        <td><strong>4 Desk Wallpapers, 5 Web Audio Tracks, Quests &amp; Quiz</strong></td>
      </tr>
      <tr>
        <td><strong>Offline / Localhost Use</strong></td>
        <td>Desktop install required</td>
        <td>No (Always online)</td>
        <td>No (Account &amp; cloud)</td>
        <td><strong>Single HTML5 SPA + Localhost SQLite Launcher (.app)</strong></td>
      </tr>
    </tbody>
  </table>

  <h3>2.5 Research Gaps Identified in Literature Survey</h3>
  <p>
    Our survey identifies four systemic gaps hindering mainstream educational tools: (1) severe fragmentation across note editors, diagramming utilities, speech synthesizers, and quiz trackers; (2) flat, robotic Text-to-Speech pronunciation in bilingual Hinglish contexts that induces listening fatigue; (3) stateless chat histories that fail to reinforce individual weak quiz concepts across future sessions; and (4) cloud-lock friction requiring server setups or constant paid subscriptions.
  </p>
  <div class="num-foot">4</div>
</section>

<section class="page-break">
  <h3>2.6 Technology Review Summary</h3>
  <ul>
    <li><strong>HTML5 Canvas 2D Graphics Pipeline:</strong> Provides 60fps spring-interpolated pan/zoom transforms, rounded glassmorphic node cards, multi-pass contrast-halo Bezier curves, animated data-flow orbs, and instant PNG/Print export without heavy third-party DOM graph frameworks.</li>
    <li><strong>Web Compression Streams &amp; Client PDF Rendering:</strong> Utilizes native W3C <code>DecompressionStream('deflate' / 'deflate-raw')</code> to inspect PKZIP headers and extract <code>word/document.xml</code> directly from <code>Uint8Array</code> buffers, paired seamlessly with Mozilla PDF.js (up to 150 pages per document).</li>
    <li><strong>Expressive Hybrid Voice Synthesis:</strong> Evaluates available OS and browser speech engines through quantitative heuristic weighting (<code>scoreVoice</code>) alongside optional Gemini 2.5 Flash Preview 24kHz PCM-to-WAV neural audio generation and dual-host podcast scripting.</li>
    <li><strong>Zero-Asset Procedural Web Audio DSP:</strong> Synthesizes Lofi Rhodes jazz chord progressions (<code>Cmaj7&rarr;Am7&rarr;Fmaj7&rarr;G6</code>), 10 Hz binaural alpha pads, filtered brown-noise rainfall, wind chimes, and fireplace crackles purely via Web Audio nodes.</li>
    <li><strong>Localhost Persistence &amp; Desktop Integration:</strong> Couples a zero-dependency Python <code>ThreadingHTTPServer</code> and relational SQLite database with a compiled macOS <code>.app</code> launcher so students launch directly into an authenticated localhost workspace with zero CLI commands.</li>
  </ul>

  <h3>2.7 Platform &amp; Browser Technology Capability Matrix</h3>
  <table class="data-table">
    <thead>
      <tr>
        <th style="width:28%;">Web / Runtime API</th>
        <th style="width:26%;">Client / Host Support</th>
        <th>Applied Engineering Role in MindPulse AI</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><code>CanvasRenderingContext2D</code></td>
        <td>All modern Chromium / Safari</td>
        <td>High-DPI spatial rendering, smooth drag physics, curve hit-testing, PNG export.</td>
      </tr>
      <tr>
        <td><code>DecompressionStream</code></td>
        <td>Chrome 80+ / Safari 16.4+</td>
        <td>In-memory binary PKZIP <code>.docx</code> decompression &amp; raw PDF stream fallback.</td>
      </tr>
      <tr>
        <td><code>AudioContext</code> / Web Audio</td>
        <td>W3C Standard (Zero deps)</td>
        <td>Real-time oscillator synthesis, biquad filtering, gain envelopes &amp; WAV decoding.</td>
      </tr>
      <tr>
        <td><code>Python sqlite3 + PBKDF2</code></td>
        <td>Python 3.10+ Stdlib (macOS)</td>
        <td>Persistent localhost user accounts (120k SHA-256 rounds), history &amp; XP state sync.</td>
      </tr>
    </tbody>
  </table>
  <div class="num-foot">5</div>
</section>

<!-- CHAPTER 3: PROBLEM FORMULATION (STRICTLY 1 PAGE) -->
<section class="page-break">
  <h2 class="chap-title">Chapter 3: Problem Formulation</h2>
  <h3>3.1 Problem Statement</h3>
  <p>
    Students studying dense STEM and Humanities curricula face high cognitive friction when converting raw textbooks, lecture PDFs, and video recordings into memorable exam-ready mental models. Existing conversational AI chatbots emit long, monolithic prose blocks that bypass visual encoding, lack interactive anatomical diagrams, lose record of concepts previously missed in practice quizzes, and trap bilingual learners inside flat robotic voice synthesis across fragmented single-purpose tabs.
  </p>

  <h3>3.2 Specific Technical &amp; Pedagogical Bottlenecks</h3>
  <ol>
    <li><strong>Passive Single-Turn Interaction:</strong> Standard chat interfaces stall waiting for manual follow-up prompts instead of executing a cohesive study pipeline (audit weak spots &rarr; retrieve docs &rarr; sketch visual map &rarr; explain verbally &rarr; administer targeted quiz).</li>
    <li><strong>Spatial Overlap &amp; Poor Contrast in Auto-Diagrams:</strong> Naive mind-map generators overlap sibling nodes over complex wallpapers and fail to cleanly classify <em>Types</em>, comparative <em>Pros/Cons</em>, and ordered procedural steps.</li>
    <li><strong>Robotic Monotone Voice Output:</strong> Default speech dispatchers select unnatural novelty voices (e.g., <code>Fred</code>, <code>Rishi</code>) without sentence pacing or Hinglish phonetic tuning, causing rapid learner fatigue.</li>
    <li><strong>Closed-End Unanswered Queries &amp; Terminal Friction:</strong> Offline apps often dead-end on unindexed topics rather than bridging smoothly to external web/AI tools, while server-backed student portals frequently require manual CLI commands each time they are started.</li>
  </ol>

  <h3>3.3 Significance of Proposed Research Work</h3>
  <p>
    Resolving these bottlenecks inside a unified, client-resilient Study Operating System with a double-clickable localhost backend empowers learners across both offline laptops and connected labs to sustain consistent daily revision habits, convert complex syllabi into spatial diagrams instantaneously, and strengthen long-term examination recall.
  </p>
  <div class="num-foot">6</div>
</section>

<!-- CHAPTER 4: OBJECTIVES OF PROPOSED WORK (STRICTLY 1 PAGE) -->
<section class="page-break">
  <h2 class="chap-title">Chapter 4: Objectives of Proposed Work</h2>
  <p>
    The primary objective of the <strong>MindPulse AI</strong> internship project is to engineer, integrate, and verify an autonomous, visually inviting, browser-native AI Study Operating System backed by seamless localhost persistence. The specific technical and educational objectives accomplished are:
  </p>
  <ul>
    <li><strong>Objective 1 — Autonomous 7-Tool Study Orchestrator:</strong> Build a ReAct-inspired planning engine parsing English, Hindi, and Hinglish goals across memory inspection, RAG/Web lookup, diagram creation, biological atlas inspection, voice coaching, Pomodoro scheduling, and adaptive quizzing.</li>
    <li><strong>Objective 2 — Collision-Free Multi-Layout Visual Engine:</strong> Implement a high-DPI HTML5 Canvas pipeline supporting Mind-Map, Flowchart, Tree, and Timeline modes via 6-pass 2D relaxation, contrast-halo branches, auto-divided Types summaries, and printable PDF study kits.</li>
    <li><strong>Objective 3 — Client-Side 3-Layer Hybrid RAG Vault:</strong> Construct browser-native PDF (up to 150 pages), binary DOCX, transcript, and video speech capture indexing using L2 TF-IDF cosine vectors alongside optional Gemini 2.5 Flash, Wikipedia/DuckDuckGo REST, and 1-click External AI Paste-to-Teach links.</li>
    <li><strong>Objective 4 — Interactive Biological SVG Labs:</strong> Author clickable anatomical SVG modules (Human Heart, Eukaryotic Cell, Human Brain, Photosynthesis) supporting individual organelle/chamber inspection, animated workflow demos, and 1-click canvas sync.</li>
    <li><strong>Objective 5 — Expressive Hinglish Voice &amp; Ambient Music Studio:</strong> Develop heuristic neural voice ranking (6 personas + Duo Podcast + Gemini 24kHz PCM WAV TTS) paired with 5 zero-MP3 procedural Web Audio study soundscapes.</li>
    <li><strong>Objective 6 — Habit Retention &amp; Zero-Terminal Localhost Portal:</strong> Integrate 4 switchable study wallpapers, Saved History &amp; Analytics dashboards, XP Daily Quests, Weak-Topics Radar, and a compiled macOS <code>.app</code> launching <code>server.py</code> with SQLite PBKDF2 login.</li>
  </ul>
  <div class="num-foot">7</div>
</section>

<!-- CHAPTER 5: PROJECT DESIGN + 12 MULTI-THEME SNAPSHOTS (7 FULL PAGES) -->
<section class="page-break">
  <h2 class="chap-title">Chapter 5: Project Design &amp; System Architecture</h2>
  <h3>5.1 High-Level Modular Architecture</h3>
  <p>
    MindPulse AI follows a decoupled, event-driven Single-Page Application (SPA) architecture organized into five modular layers above an animated wallpaper backdrop stack (<code>#studyWallpaper</code> + <code>#wallpaperWash</code> + HTML5 <code>&lt;canvas&gt;</code>) and optionally synchronized with Python localhost persistence.
  </p>

  <div class="arch-box">
    <svg viewBox="0 0 700 225" width="100%" style="max-height:195px;">
      <rect x="20" y="14" width="660" height="40" rx="8" fill="#4f46e5"/>
      <text x="350" y="39" fill="#fff" font-size="13" font-weight="bold" text-anchor="middle" font-family="Arial">PRESENTATION &amp; AMBIENT UX LAYER (Splash Intro • 4 Wallpapers • Music Studio • Lumi Quests)</text>
      <path d="M350 54 L350 74" stroke="#64748b" stroke-width="2"/>
      <rect x="45" y="74" width="610" height="42" rx="8" fill="#0891b2"/>
      <text x="350" y="99" fill="#fff" font-size="12.5" font-weight="bold" text-anchor="middle" font-family="Arial">AUTONOMOUS AI AGENT PLANNER (ReAct 7-Tool Orchestrator + Weak-Spot Memory)</text>
      <path d="M120 116 L120 140 M350 116 L350 140 M580 116 L580 140" stroke="#64748b" stroke-width="2"/>
      <rect x="25" y="140" width="195" height="65" rx="8" fill="#eef2ff" stroke="#4f46e5" stroke-width="1.5"/>
      <text x="122" y="164" fill="#1e3a8a" font-size="11.5" font-weight="bold" text-anchor="middle" font-family="Arial">Visual Canvas &amp; Bio Atlas</text>
      <text x="122" y="182" fill="#475569" font-size="10" text-anchor="middle" font-family="Arial">Mind-Map, Flowchart, Tree,</text>
      <text x="122" y="195" fill="#475569" font-size="10" text-anchor="middle" font-family="Arial">Interactive SVG Diagrams</text>
      <rect x="252" y="140" width="195" height="65" rx="8" fill="#ecfdf5" stroke="#059669" stroke-width="1.5"/>
      <text x="350" y="164" fill="#065f46" font-size="11.5" font-weight="bold" text-anchor="middle" font-family="Arial">3-Layer Hybrid RAG Vault</text>
      <text x="350" y="182" fill="#475569" font-size="10" text-anchor="middle" font-family="Arial">PDF/DOCX/Video TF-IDF Index</text>
      <text x="350" y="195" fill="#475569" font-size="10" text-anchor="middle" font-family="Arial">+ Gemini + Web + Ext AI Links</text>
      <rect x="478" y="140" width="198" height="65" rx="8" fill="#fffbeb" stroke="#d97706" stroke-width="1.5"/>
      <text x="577" y="164" fill="#92400e" font-size="11.5" font-weight="bold" text-anchor="middle" font-family="Arial">Localhost DB &amp; Voice/Quiz</text>
      <text x="577" y="182" fill="#475569" font-size="10" text-anchor="middle" font-family="Arial">Gemini TTS + 6 Personas</text>
      <text x="577" y="195" fill="#475569" font-size="10" text-anchor="middle" font-family="Arial">SQLite Sync + Adaptive MCQs</text>
    </svg>
    <div class="fig-cap">Figure 5.1: Layered Architecture of MindPulse AI Agentic Study Operating System</div>
  </div>

  <h3>5.2 UI Workspace Spatial Ergonomics &amp; Multi-Theme Token System</h3>
  <p>
    At standard <code>1440×900</code> laptop viewports, floating glassmorphic toolbars keep over 75% of the canvas unobstructed above custom desk wallpapers. Table 5.1 documents the adaptive CSS custom-property palette across all four built-in visual themes so contrast and edge halos remain legible day or night.
  </p>
  <table class="data-table">
    <thead>
      <tr>
        <th style="width:20%;">Study Theme</th>
        <th style="width:22%;">Backdrop Asset</th>
        <th style="width:18%;">Accent / Wash</th>
        <th>Primary Ergonomic Use Case</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Lofi Desk (Default)</strong></td>
        <td><code>lofi_desk.jpg</code></td>
        <td><code>#4f46e5</code> / Warm amber</td>
        <td>Golden-hour warm atmosphere ideal for afternoon reading &amp; mind-mapping.</td>
      </tr>
      <tr>
        <td><strong>Rainy Night (Dark)</strong></td>
        <td><code>midnight_rain.jpg</code></td>
        <td><code>#6366f1</code> / Slate <code>#0b0f19</code></td>
        <td>Low-glare night study mode paired cleanly with Web Audio Rain &amp; Lofi tracks.</td>
      </tr>
      <tr>
        <td><strong>Matcha Cafe</strong></td>
        <td><code>matcha_morning.jpg</code></td>
        <td><code>#059669</code> / Mint <code>#eef5ef</code></td>
        <td>Refreshing morning study sanctuary for flashcards, quests, and analytics.</td>
      </tr>
      <tr>
        <td><strong>Clean Paper</strong></td>
        <td>CSS Micro-Dot Grid</td>
        <td><code>#4f46e5</code> / Parchment</td>
        <td>Distraction-free dot-grid paper optimized for print PDFs and exam revision.</td>
      </tr>
    </tbody>
  </table>
  <div class="num-foot">8</div>
</section>

<section class="page-break">
  <h3>5.3 Live Project Snapshots — Brand Launch &amp; Lofi Desk Mind-Map Canvas</h3>
  <div class="fig-stack">
    <div class="fig-card">
      <img src="{snap_uri('01_splash_screen.png')}" alt="MindPulse Splash"/>
      <div class="fig-cap">Snapshot 5.1: Animated YouTube-Style Brand Opening Splash Screen — Cosmic neural crest greeting</div>
    </div>
    <div class="fig-card">
      <img src="{snap_uri('02_lofi_canvas_mindmap.png')}" alt="Lofi Canvas MindMap"/>
      <div class="fig-cap">Snapshot 5.2: Cozy Lofi Desk Wallpaper &amp; Collision-Free Frosted Glass Mind-Map with Halo Curves</div>
    </div>
  </div>
  <p>
    Snapshot 5.1 shows the smooth SVG stroke-drawing launch splash crest displayed for 1.75 seconds upon opening MindPulse AI. Snapshot 5.2 demonstrates the primary visual workspace over the illustrated golden-hour study desk, where frosted-glass nodes render cleanly via 2D spacing relaxation and adaptive contrast edge halos.
  </p>
  <div class="num-foot">9</div>
</section>

<section class="page-break">
  <h3>5.4 Live Project Snapshots — Autonomous AI Agent &amp; Human Heart Atlas</h3>
  <div class="fig-stack">
    <div class="fig-card">
      <img src="{snap_uri('03_autonomous_ai_agent.png')}" alt="AI Agent Cockpit"/>
      <div class="fig-cap">Snapshot 5.3: Autonomous 7-Tool AI Agent Executing Full Pipeline &amp; Hinglish Voice Coaching (+40 XP)</div>
    </div>
    <div class="fig-card">
      <img src="{snap_uri('04_biology_atlas_heart.png')}" alt="Biology Atlas"/>
      <div class="fig-cap">Snapshot 5.4: Interactive Biological SVG Atlas — Human Heart Anatomy Inspection &amp; Working Demo</div>
    </div>
  </div>
  <p>
    Snapshot 5.3 illustrates the Autonomous Agent Cockpit completing a multi-step Hinglish mission (checking memory, generating concepts, preparing anatomical visuals, narrating intuition via Kabir voice, starting a 15-minute Pomodoro timer, and awarding quest XP). Snapshot 5.4 showcases clickable cardiac chambers alongside synchronized circulation steps.
  </p>
  <div class="num-foot">10</div>
</section>

<section class="page-break">
  <h3>5.5 Live Project Snapshots — AI Classroom Teacher &amp; Hybrid RAG Vault</h3>
  <div class="fig-stack">
    <div class="fig-card">
      <img src="{snap_uri('05_ai_classroom_teacher.png')}" alt="AI Classroom Teacher"/>
      <div class="fig-cap">Snapshot 5.5: Multilingual AI Classroom Teacher Whiteboard, 6 Expressive Speakers &amp; Paste-to-Teach</div>
    </div>
    <div class="fig-card">
      <img src="{snap_uri('06_rag_knowledge_vault.png')}" alt="RAG Knowledge Vault"/>
      <div class="fig-cap">Snapshot 5.6: 3-Layer Client Hybrid RAG Vault (PDF/DOCX TF-IDF Vector Scoring &amp; External AI Bridge)</div>
    </div>
  </div>
  <p>
    Snapshot 5.5 presents the structured Teacher Whiteboard featuring analogical explanations, exam bullet points, memory tricks, and voice persona switching. Snapshot 5.6 highlights client-side TF-IDF vector chunk retrieval (<code>40% match</code>) over uploaded lecture documents alongside 1-click Google, Gemini, ChatGPT, and Claude reference buttons.
  </p>
  <div class="num-foot">11</div>
</section>

<section class="page-break">
  <h3>5.6 Live Project Snapshots — Rainy Night Music Studio &amp; Matcha Daily Quests</h3>
  <div class="fig-stack">
    <div class="fig-card">
      <img src="{snap_uri('07_rainy_night_music_studio.png')}" alt="Rainy Night Music Studio"/>
      <div class="fig-cap">Snapshot 5.7: Rainy Midnight Dark Theme Wallpaper &amp; 5-Track Procedural Web Audio Music Studio</div>
    </div>
    <div class="fig-card">
      <img src="{snap_uri('08_matcha_quiz_quests.png')}" alt="Matcha Quiz and Quests"/>
      <div class="fig-cap">Snapshot 5.8: Matcha Cafe Wallpaper, Lumi Daily Quests Checklist &amp; Adaptive Quiz Drawer</div>
    </div>
  </div>
  <p>
    Snapshot 5.7 illustrates dark-mode legibility over the Rainy Night illustration while streaming real-time synthesized Lofi Chill Chords without external MP3 assets. Snapshot 5.8 switches seamlessly into the green Matcha Cafe aesthetic, highlighting Lumi Companion quest tracking (<code>2/3 Quests</code>) paired with interactive MCQ self-testing.
  </p>
  <div class="num-foot">12</div>
</section>

<section class="page-break">
  <h3>5.7 Live Project Snapshots — Clean Paper Study Kit &amp; Dark Cell Biology Atlas</h3>
  <div class="fig-stack">
    <div class="fig-card">
      <img src="{snap_uri('10_clean_paper_flowchart_notes.png')}" alt="Clean Paper Notes"/>
      <div class="fig-cap">Snapshot 5.9: Distraction-Free Clean Paper Dot-Grid Theme with Operating System Map &amp; Structured Notes</div>
    </div>
    <div class="fig-card">
      <img src="{snap_uri('11_rainy_cell_bio_atlas.png')}" alt="Rainy Cell Biology Atlas"/>
      <div class="fig-cap">Snapshot 5.10: Rainy Night Dark-Mode Eukaryotic Cell Biology SVG Atlas (Mitochondria ATP Highlighted)</div>
    </div>
  </div>
  <p>
    Snapshot 5.9 demonstrates the high-contrast Clean Paper dot-grid theme designed for minimalist exam focus, displaying the live Operating System Mind-Map alongside auto-generated flowchart previews and structured Study Kit notes. Snapshot 5.10 showcases interactive dark-themed Eukaryotic Cell organelle inspection inside Biology Atlas.
  </p>
  <div class="num-foot">13</div>
</section>

<section class="page-break">
  <h3>5.8 Live Project Snapshots — Saved History Portal &amp; Wallpaper Vibe Studio</h3>
  <div class="fig-stack">
    <div class="fig-card">
      <img src="{snap_uri('12_matcha_analytics_history.png')}" alt="Saved Study History"/>
      <div class="fig-cap">Snapshot 5.11: Matcha Theme Saved Study History Portal with One-Click Session Restoration Cards</div>
    </div>
    <div class="fig-card">
      <img src="{snap_uri('13_lofi_hierarchy_pomo_bridge.png')}" alt="Wallpaper Switcher"/>
      <div class="fig-cap">Snapshot 5.12: Interactive Student Study Vibe Switcher (4 Themes, Scene Clarity Slider &amp; Custom Upload)</div>
    </div>
  </div>
  <p>
    Snapshot 5.11 displays the persistent Saved Study History dashboard (synchronized via localhost SQLite DB), allowing learners to restore prior concepts, notes, and flashcards instantaneously. Snapshot 5.12 exhibits the visual Study Vibe popover enabling instant switching across Lofi Desk, Rainy Night, Matcha Cafe, Clean Paper, and custom user backdrops.
  </p>
  <div class="num-foot">14</div>
</section>

<!-- CHAPTER 6: SOFTWARE IMPLEMENTATION (4 FULL PAGES) -->
<section class="page-break">
  <h2 class="chap-title">Chapter 6: Software Implementation</h2>
  <h3>6.1 Technology Stack &amp; Zero-Terminal Localhost Architecture</h3>
  <p>
    MindPulse AI pairs client-side Web APIs (<code>HTML5 Canvas</code>, <code>SVG</code>, <code>Web Audio API</code>, <code>Web Speech API</code>, <code>DecompressionStream</code>, and <code>PDF.js</code>) inside <code>index.html</code> with a lightweight Python stdlib server (<code>server.py</code> + SQLite <code>mindpulse_data.db</code> on <code>localhost:8765</code>) and compiled macOS bundle (<code>Start MindPulse AI.app</code>) so students authenticate without terminal commands.
  </p>
  <div class="fig-card" style="width: 126mm; margin: 4pt auto 6pt auto;">
    <img src="{snap_uri('09_localhost_login_portal.png')}" alt="Localhost Login Portal" style="max-height: 68mm;"/>
    <div class="fig-cap">Figure 6.1: Localhost Student Login Portal with Persistent SQLite Sync &amp; 1-Click Demo Sign-In</div>
  </div>
  <table class="data-table">
    <thead>
      <tr>
        <th style="width:24%;">REST Endpoint</th>
        <th style="width:14%;">Method</th>
        <th>Database Operation &amp; Session Security Behavior (<code>server.py</code>)</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><code>/api/signup</code> &amp; <code>/api/login</code></td>
        <td><code>POST</code></td>
        <td>Salted PBKDF2-HMAC-SHA256 verification; issues 30-day <code>HttpOnly; SameSite=Lax</code> cookie.</td>
      </tr>
      <tr>
        <td><code>/api/demo-login</code></td>
        <td><code>POST</code></td>
        <td>One-click instant authentication into seeded student profile (<code>IDEAL0336SAC292023</code>).</td>
      </tr>
      <tr>
        <td><code>/api/me</code>, <code>/api/state</code>, <code>/api/history</code></td>
        <td><code>GET / POST</code></td>
        <td>Restores XP, study streaks, Weak Topics, theme vibe, and up to 25 mind-map snapshots per user.</td>
      </tr>
    </tbody>
  </table>
  <div class="num-foot">15</div>
</section>

<section class="page-break">
  <h3>6.2 Autonomous 7-Tool ReAct Agent Implementation</h3>
  <p>
    When <code>runAgentMission(goal)</code> triggers, <code>planAgentMission(goal)</code> evaluates the student's prompt, indexed RAG chunk arrays, and persistent Weak Topics (<code>mp_weak_topics</code>). When a Google Gemini 2.5 Flash key is supplied, the agent solicits a structured JSON tool plan; otherwise, an offline rule-based Hinglish/English planner sequences up to seven tools cleanly:
  </p>
  <ul>
    <li><strong><code>inspect_memory</code> &amp; <code>search_rag_web</code>:</strong> Reads past quiz errors and local TF-IDF document scores before consulting Wikipedia REST v1 / DuckDuckGo APIs or rendering Google/Gemini/ChatGPT/Claude handoff links.</li>
    <li><strong><code>build_mindmap</code> &amp; <code>open_bio_atlas</code>:</strong> Builds collision-free canvas graphs alongside divided <em>Types</em> sections, Flashcards, and clickable anatomical Biology SVG views.</li>
    <li><strong><code>teach_voice</code>, <code>start_timer</code> &amp; <code>adaptive_quiz</code>:</strong> Delivers Hinglish or English audio explanations, initiates custom Pomodoro countdowns, and prioritizes missed concepts first in interactive MCQs.</li>
  </ul>

  <h3>6.3 Client-Side 3-Layer Hybrid RAG &amp; Binary Document Parsing</h3>
  <p>
    In <code>handleRagFiles()</code>, uploaded <code>.pdf</code> files parse via <code>pdfjsLib</code> (up to 150 pages) with native <code>DecompressionStream('deflate')</code> stream fallback. Uploaded <code>.docx</code> archives traverse local PKZIP file headers directly inside <code>Uint8Array</code> buffers and inflate <code>word/document.xml</code> using <code>DecompressionStream('deflate-raw')</code>. Passages are segmented into overlapping 3-sentence windows preserving both Latin alphanumeric and Devanagari Unicode script (<code>\u0900-\u097f</code>) for L2-normalized cosine scoring inside <code>ragRetrieve()</code>.
  </p>

  <h3>6.4 2D Collision-Free Mind-Map Layout Algorithm</h3>
  <p>
    <code>layoutNodes()</code> places primary branches bilaterally at <code>&plusmn;230px</code>, recurses subtrees dynamically inward before viewport clipping, and runs 6 collision-relaxation passes enforcing minimum bounding spacing (<code>dx &lt; 190 &amp;&amp; dy &lt; 56</code>). During <code>render()</code>, curved Bezier edges draw beneath an adaptive halo stroke so diagrams stay sharp above any backdrop.
  </p>
  <div class="num-foot">16</div>
</section>

<section class="page-break">
  <h3>6.5 Expressive Multilingual Voice Engine &amp; Procedural Audio Studio</h3>
  <p>
    To eliminate flat robotic TTS ("dead voice"), <code>scoreVoice()</code> evaluates every installed OS speech synthesizer across linguistic clarity, neural indicators, and locale match before splitting explanations at punctuation boundaries with dynamic pitch/rate modulation (<code>speakPhraseQueue</code>). For users supplying a Gemini API key, <code>speakWithGeminiTTS()</code> fetches studio 24kHz PCM audio streams and wraps them inside valid RIFF WAV headers in browser memory.
  </p>
  <p>
    Simultaneously, the built-in <strong>Study Music Studio</strong> generates five continuous soundscapes strictly via Web Audio API oscillators, stereo detuned Rhodes pads, and filtered noise generators — guaranteeing zero bandwidth consumption during offline revision.
  </p>
  <table class="data-table">
    <thead>
      <tr>
        <th style="width:26%;">Audio Feature / Engine</th>
        <th style="width:26%;">DSP / Scoring Parameter</th>
        <th>Auditory &amp; Pedagogical Behavior</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Browser Voice Ranker</strong></td>
        <td><code>scoreVoice()</code> (+345 vs -500)</td>
        <td>Selects <code>Google हिन्दी</code>, Siri <code>Tara</code>/<code>Aman</code>; suppresses robotic <code>Fred</code>/<code>Zarvox</code> voices.</td>
      </tr>
      <tr>
        <td><strong>Duo Podcast Banter</strong></td>
        <td>Alternating 2-host queue</td>
        <td>Splits complex lessons into lively conversational Hindi/English back-and-forth exchanges.</td>
      </tr>
      <tr>
        <td><strong>Gemini Neural Audio</strong></td>
        <td>24kHz 16-bit PCM &rarr; WAV</td>
        <td>Synthesizes natural warmth via <code>Aoede</code>, <code>Puck</code>, <code>Kore</code>, and <code>Fenrir</code> voices.</td>
      </tr>
      <tr>
        <td><strong>Lofi Chill Chords</strong></td>
        <td><code>Cmaj7&rarr;Am7&rarr;Fmaj7&rarr;G6</code></td>
        <td>Warm filtered triangle/sine electric piano voicings promoting calm deep focus.</td>
      </tr>
      <tr>
        <td><strong>Alpha, Rain, Forest, Fire</strong></td>
        <td>10 Hz binaural + Brown noise</td>
        <td>Custom biquad-filtered nature textures with adjustable gain slider (0%–100%).</td>
      </tr>
    </tbody>
  </table>
  <div class="num-foot">17</div>
</section>

<section class="page-break">
  <h3>6.6 Verification &amp; Automated Test Suite Results</h3>
  <p>
    End-to-end validation combined Apple JavaScriptCore (<code>jsc</code>) static syntax parsing, Headless Google Chrome DOM/visual checks (<code>1440×840</code> &amp; <code>1440×900</code>), and Python localhost HTTP/SQLite endpoint assertions:
  </p>
  <table class="data-table">
    <thead>
      <tr>
        <th style="width:26%;">Test Module</th>
        <th style="width:34%;">Verification Technique</th>
        <th>Observed Verification Outcome</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>Core JavaScript Engine</td>
        <td><code>jsc</code> full parse + Chrome console check</td>
        <td><strong>PASS</strong> — Zero syntax errors; zero runtime errors on load.</td>
      </tr>
      <tr>
        <td>Localhost SQLite Portal</td>
        <td>Round-trip HTTP handler &amp; DB assertions</td>
        <td><strong>PASS</strong> — Signup, login, <code>/api/me</code>, XP &amp; history sync verified.</td>
      </tr>
      <tr>
        <td>Autonomous 7-Tool Agent</td>
        <td>E2E Chrome run (Heart Exam / Black Holes)</td>
        <td><strong>PASS</strong> — All 5 visual stages observed &amp; XP quests awarded.</td>
      </tr>
      <tr>
        <td>External AI Paste Bridge</td>
        <td><code>Quantum Entanglement</code> query + paste load</td>
        <td><strong>PASS</strong> — Generated Google/ChatGPT/Claude URLs &amp; lesson.</td>
      </tr>
      <tr>
        <td>Hinglish Voice Scoring</td>
        <td>System synthesizer rank + 24kHz WAV check</td>
        <td><strong>PASS</strong> — Neural voices ranked 345/335/330 above 80/flat.</td>
      </tr>
      <tr>
        <td>Procedural Music Studio</td>
        <td>State transitions across all 5 Web Audio tracks</td>
        <td><strong>PASS</strong> — Verified Lofi, Alpha, Rain, Forest, Fire &amp; volume gain.</td>
      </tr>
    </tbody>
  </table>

  <h3>6.7 Security, Privacy &amp; Performance Benchmarks</h3>
  <ul>
    <li><strong>Cryptographic Password Hardening:</strong> Localhost account creation hashes passwords via <code>120,000</code> iterations of <code>PBKDF2-HMAC-SHA256</code> with 16-byte cryptographic per-user salts and constant-time digest comparison (<code>hmac.compare_digest</code>).</li>
    <li><strong>Cookie &amp; Offline Resilience:</strong> Sessions bind random URL-safe 256-bit tokens inside <code>HttpOnly; SameSite=Lax</code> cookies while keeping complete offline capability via <code>localStorage</code> parity when run standalone.</li>
    <li><strong>Footprint Efficiency:</strong> Core web client bundles cleanly into ~292 KB single-file HTML paired with compressed local study wallpaper assets, eliminating database administration or cloud latency.</li>
  </ul>
  <div class="num-foot">18</div>
</section>

<!-- CHAPTER 7: CONCLUSION & FUTURE SCOPE (1 FULL PAGE) -->
<section class="page-break">
  <h2 class="chap-title">Chapter 7: Conclusion &amp; Future Scope</h2>
  <h3>7.1 Conclusion</h3>
  <p>
    <strong>MindPulse AI</strong> demonstrates that an autonomous, visually compelling, emotionally supportive Study Operating System can execute cleanly in standard web browsers while offering optional one-click localhost database persistence without terminal setup. By unifying a 7-Tool ReAct orchestrator, collision-free multi-layout diagramming, interactive Biology anatomical SVGs, local PDF/DOCX/Video TF-IDF RAG, expressive English/Hinglish/Hindi voice coaching, ambient study music, and gamified mastery loops, the platform transforms isolated textbook reading into an active, high-retention workflow.
  </p>

  <h3>7.2 Key Engineering Contributions</h3>
  <ul>
    <li>Eliminated tool fragmentation across notes, flowcharts, TTS readers, timers, and flashcard quizzes inside one responsive glassmorphic canvas.</li>
    <li>Resolved closed-end offline query failures through pre-filled external AI reference links paired directly with Paste-to-Teach whiteboard synthesis.</li>
    <li>Solved flat robotic Hinglish narration using intelligent voice-scoring heuristics, Duo Podcast dialogue framing, and Gemini 2.5 Flash Neural Audio support.</li>
    <li>Removed CLI barriers by bundling a compiled macOS 1-click app (<code>Start MindPulse AI.app</code>) driving a persistent SQLite student portal on <code>http://localhost:8765</code>.</li>
  </ul>

  <h3>7.3 Future Scope &amp; Roadmap</h3>
  <ul>
    <li><strong>Offline In-Browser WebGPU Small Language Models:</strong> Integrating quantized WebLLM / Gemma inference directly inside Chromium WebGPU shaders for generative synthesis completely offline.</li>
    <li><strong>Real-Time Collaborative Classrooms:</strong> Extending localhost sync via optional WebSocket/Supabase channels for shared live concept maps and peer quiz leaderboards.</li>
    <li><strong>Cross-Subject SVG Simulation Labs &amp; SM-2 PWA:</strong> Expanding Biology diagrams into interactive Physics ray optics and Computer Science sorting steppers packaged as an offline mobile PWA with SM-2 spaced repetition.</li>
  </ul>

  <h3>7.4 Alignment with AICTE IDEA Lab SmartFab Vision</h3>
  <p>
    Completed under the mentorship of <strong>Siju George (Assistant Professor, AICTE IDEA Lab, LNCT Bhopal)</strong>, this project reflects IDEA Lab's core mandate of practical, student-centric innovation — building deployable software engineering prototypes that elevate everyday learning accessibility and problem-solving confidence.
  </p>
  <div class="num-foot">19</div>
</section>

<!-- REFERENCES (1 FULL PAGE) -->
<section class="last-page">
  <h2 class="chap-title">References</h2>
  <ol style="line-height: 1.58; font-size: 10.6pt;">
    <li>Lewis, P., Perez, E., Piktus, A., et al. (2020). <em>Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks</em>. Advances in Neural Information Processing Systems (NeurIPS 33), 9459–9474.</li>
    <li>Yao, S., Zhao, J., Yu, D., et al. (2023). <em>ReAct: Synergizing Reasoning and Acting in Language Models</em>. International Conference on Learning Representations (ICLR).</li>
    <li>Vaswani, A., Shazeer, N., Parmar, N., et al. (2017). <em>Attention Is All You Need</em>. Advances in Neural Information Processing Systems (NeurIPS 30).</li>
    <li>Nesbit, J. C., &amp; Adesope, O. O. (2006). <em>Learning With Concept and Knowledge Maps: A Meta-Analysis</em>. Review of Educational Research, 76(3), 413–448.</li>
    <li>Karpicke, J. D., &amp; Roediger, H. L. (2008). <em>The Critical Importance of Retrieval for Learning</em>. Science, 319(5865), 966–968.</li>
    <li>Paivio, A. (1986). <em>Mental Representations: A Dual Coding Approach</em>. Oxford University Press.</li>
    <li>Sweller, J. (1988). <em>Cognitive Load During Problem Solving: Effects on Learning</em>. Cognitive Science, 12(2), 257–285.</li>
    <li>Buzan, T., &amp; Buzan, B. (1996). <em>The Mind Map Book: How to Use Radiant Thinking to Maximize Your Brain's Untapped Potential</em>. Plume.</li>
    <li>Google AI for Developers (2025). <em>Gemini 2.5 Flash Text Generation &amp; Native Text-to-Speech (TTS) API Documentation</em>. https://ai.google.dev/</li>
    <li>MDN Web Docs / W3C Specifications (2025). <em>HTML5 Canvas 2D Context, Web Audio API, Web Speech API, and Compression Streams API</em>. https://developer.mozilla.org/</li>
    <li>Mozilla PDF.js Open Source Contributors (2025). <em>PDF.js Client-Side Portable Document Format Renderer</em>. https://mozilla.github.io/pdf.js/</li>
    <li>Wikimedia Foundation (2025). <em>Wikipedia REST v1 &amp; MediaWiki Action Query APIs</em>. https://en.wikipedia.org/api/rest_v1/</li>
    <li>NIST Special Publication 800-132 (2010). <em>Recommendation for Password-Based Key Derivation (PBKDF2-HMAC)</em>. National Institute of Standards and Technology.</li>
    <li>SQLite Consortium (2025). <em>SQLite Relational Database Engine &amp; Python sqlite3 Standard Library Interface</em>. https://sqlite.org/docs.html</li>
  </ol>
  <div class="num-foot">20</div>
</section>

</body>
</html>
"""

with open(HTML_OUT, "w") as f:
    f.write(html_doc)

cmd = [
    CHROME, "--headless=new", "--no-sandbox",
    "--user-data-dir=/tmp/chrome_report_pdf",
    "--disable-gpu",
    "--print-to-pdf=" + PDF_OUT,
    "--no-pdf-header-footer",
    "file://" + HTML_OUT
]
subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
print("Generated PDF:", PDF_OUT, os.path.getsize(PDF_OUT), "bytes")
