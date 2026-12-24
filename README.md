# MindPulse AI

**Autonomous Agentic Visual Study OS & Multimodal RAG Platform**

A SmartFab Internship project developed at **AICTE IDEA Lab, LNCT Bhopal (M.P.)** — designed as a unified, browser-native visual learning workspace combining structured mind maps, anatomical biology diagrams, a ReAct autonomous AI study agent, hybrid Retrieval-Augmented Generation (RAG), vernacular Hinglish/Hindi/English tutoring, ambient focus audio, and persistent localhost authentication.

---

## Student & Internship Details

| Field | Details |
| :--- | :--- |
| **Student Name** | Vanish Borkar |
| **Enrollment No.** | `0103AL241440` |
| **IDEA Lab Student ID** | `IDEAL0336SAC292023` |
| **Internship Program** | SmartFab Internship — AICTE IDEA Lab, LNCT Bhopal |
| **Faculty Guide** | Siju George, Assistant Professor, AICTE IDEA Lab, LNCT Bhopal |

---

## Key Features

- **Visual Study Canvas (`index.html`)**: Interactive HTML5 Canvas for mind maps, flowcharts, concept trees, hierarchy breakdowns, flashcards, pros/cons, and structured exam notes.
- **Interactive Biology Atlas**: Vector SVG anatomical diagrams (e.g., heart and cell structures) with step-by-step explanations and visual labels.
- **7-Tool ReAct Autonomous AI Agent**: Plans and orchestrates concept lookup, diagramming, vernacular tutoring, Pomodoro timers, and targeted practice.
- **3-Layer Hybrid RAG Knowledge Vault**: In-browser L2-normalized TF-IDF cosine retrieval over uploaded study material, paired with structured prompt bridges for external AI tools (Google, Gemini, ChatGPT, Claude) and optional Gemini API integration.
- **Multilingual AI Classroom Teacher**: Explains topics in **English, Hindi, and Hinglish** with headings, bullet points, visual flowcharts, and speech/TTS voice personas.
- **Ambient Music Studio & Custom Pomodoro**: Web Audio API focus soundscapes and configurable Pomodoro session timer.
- **Gamified Practice**: Interactive quizzes, quests, XP progress tracking, and saved session restoration.
- **4 Study Wallpapers & Themes**: Lofi Desk, Midnight Rain, Matcha Morning, and Clean Paper modes.
- **Persistent Localhost Backend (`server.py`)**: Zero-dependency Python standard library HTTP server (`http://localhost:8765`) backed by SQLite3, PBKDF2-HMAC-SHA256 password hashing (120,000 iterations), and `HttpOnly; SameSite=Lax` session cookies, with `localStorage` fallback when opened standalone.
- **One-Click macOS Launcher**: Compiled `Start MindPulse AI.app` desktop launcher and optional `Enable_AutoStart_At_Mac_Login.command` script.

---

## Visual Preview

| Localhost Login Portal | Lofi Canvas Mind Map |
| :---: | :---: |
| ![Localhost Login Portal](snapshots/09_localhost_login_portal.png) | ![Lofi Canvas Mind Map](snapshots/02_lofi_canvas_mindmap.png) |

| Autonomous AI Agent | Biology Atlas — Heart |
| :---: | :---: |
| ![Autonomous AI Agent](snapshots/03_autonomous_ai_agent.png) | ![Biology Atlas Heart](snapshots/04_biology_atlas_heart.png) |

| AI Classroom Teacher | RAG Knowledge Vault |
| :---: | :---: |
| ![AI Classroom Teacher](snapshots/05_ai_classroom_teacher.png) | ![RAG Knowledge Vault](snapshots/06_rag_knowledge_vault.png) |

| Rainy Night Music Studio | Matcha Quiz & Quests |
| :---: | :---: |
| ![Rainy Night Music Studio](snapshots/07_rainy_night_music_studio.png) | ![Matcha Quiz & Quests](snapshots/08_matcha_quiz_quests.png) |

---

## Quick Start

### Option 1: Python 3 Localhost Server (macOS / Windows / Linux)

No third-party `pip` packages are required — `server.py` uses only the Python standard library.

```bash
python3 server.py
```

Then open **`http://localhost:8765`** in your browser. On first launch, `server.py` automatically creates and initializes `mindpulse_data.db` with a ready-to-use demo student profile (plus full account sign-up).

To run on a custom port:

```bash
python3 server.py 9000
```

### Option 2: macOS Zero-Terminal Launcher

1. Double-click **`Start MindPulse AI.app`** in the project directory to launch the server and open `http://localhost:8765`.
2. *(Optional)* Run **`Enable_AutoStart_At_Mac_Login.command`** to register a login LaunchAgent so MindPulse AI starts automatically at macOS login.

### Option 3: Standalone Offline Browser Mode

Open **`index.html`** directly in any modern browser (Chrome, Edge, Safari, or Firefox). Client-side features run offline with `localStorage` persistence.

---

## Repository Structure & Deliverables

```text
.
├── index.html                              # Single-file MindPulse AI Study OS SPA
├── server.py                               # Zero-dependency Python + SQLite localhost server
├── Start MindPulse AI.app/                 # Compiled macOS desktop launcher app bundle
├── Enable_AutoStart_At_Mac_Login.command   # Optional macOS login auto-start installer
├── MindPulse_AI_Internship_Report.pdf      # Final Internship Report (24 pages, print-ready)
├── MindPulse_AI_Internship_Report.docx     # Editable Microsoft Word Report
├── MindPulse_AI_Presentation.pptx          # 10-slide widescreen presentation deck
├── assets/                                 # AICTE, IDEA Lab, LNCT logos & architecture diagram
├── wallpapers/                             # Lofi Desk, Midnight Rain & Matcha Morning backdrops
├── snapshots/                              # 13 high-resolution UI screenshots across themes
├── build_report.py                         # Report PDF generator script
├── build_docx.py                           # Report DOCX generator script
├── build_pptx.py                           # Presentation PPTX generator script
└── build_demo_video.swift                  # Native macOS demo video builder script
```

> **Note on Demo Video:** `MindPulse_AI_Demo_Video.mov` (`~251 MB`, `49.8 s`, `1280×800`, 24 fps with ambient Lofi audio) exceeds GitHub's 100 MB per-file limit and is excluded from Git tracking via `.gitignore`. Share or attach it separately via Google Drive or a GitHub Release asset.

---

## References & Core Technologies

- HTML5 Canvas 2D, SVG, Web Audio API, Web Speech API
- Python 3 Standard Library (`http.server`, `sqlite3`, `hashlib`, `secrets`)
- Optional Gemini API integration for enhanced text & TTS tutoring (no API keys are stored in this repository)
- ReAct (Yao et al., 2023) & RAG (Lewis et al., 2020) conceptual frameworks
