# RAA — The Self-Improving AI Workspace

> *The agent that grows in light.*

![RAA Logo](frontend/public/assets/raa-logo.png)

[![License](https://img.shields.io/badge/License-AGPL--3.0-or-later.svg)](LICENSE)
[![Docker](https://img.shields.io/badge/docker-compose-blue)](docker-compose.yml)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-brightgreen)](https://www.python.org/)

RAA is a **modern, local-first AI workspace** that unifies chat, autonomous agents, deep research, and persistent memory — wrapped in a sleek, solar-themed interface. It blends the workspace richness of Odysseus, the self-improving cognition of Hermes, and the multi-agent coordination of Wayland.

## ✨ Features

### Core Workspace (Odysseus-inspired)
- **Chat** — multi-model conversations (OpenAI, Anthropic, Ollama, OpenRouter, vLLM, llama.cpp)
- **Deep Research** — autonomous multi-step research with visual reports
- **Documents** — multi-tab markdown/HTML/CSV editor with AI suggestions
- **Email** — IMAP/SMTP with AI triage, auto-summary, and draft replies
- **Calendar + Tasks** — local-first with CalDAV sync, reminders, and agent scheduling

### Agent Engine (Hermes-inspired)
- **Self-Improving Loop** — skills that evolve from usage, autonomous prompt refinement
- **Persistent Memory** — vector + keyword retrieval across sessions, user modeling
- **Skill Marketplace** — import/export community skills, auto-curated recommendations
- **Model-Agnostic** — hot-swap providers with `raa model`; no lock-in

### Multi-Agent Coordinator (Wayland-inspired)
- **Cowork Mode** — set goals, let RAA assemble specialist agents autonomously
- **MCP Native** — connect any Model Context Protocol server via stdio, SSE, or HTTP
- **Constitution** — editable plain-English rulebook enforced on every turn
- **Team Blackboards** — shared workspace state across collaborating agents

### Developer & Power-User
- **Built-in Terminal** — shell access, Git integration, Docker compose
- **Workflow Library** — 100+ pre-built end-to-end workflows (reports, audits, pipelines)
- **API + Webhooks** — programmatic access and integrations
- **PWA** — install on mobile, laptop, or dashboard kiosk

## 🎨 Design Principles

1. **Solar Hierarchy** — gold accents against deep obsidian; light draws the eye
2. **Minimal Cognitive Load** — single-pane layout, collapsible sidebars, command palette
3. **Instant Onboarding** — first launch walks through provider setup in < 3 minutes
4. **Local-First** — everything runs on your hardware; cloud is optional
5. **Accessible** — keyboard-driven, ARIA-compliant, high-contrast mode

## 🚀 Quick Start

### Docker (Recommended)
```bash
git clone https://github.com/minagayid/RAA.git
cd raa
cp .env.example .env
docker compose up -d --build
```

Open `http://localhost:8000`.

### Native
```bash
git clone https://github.com/minagayid/RAA.git
cd raa
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
raa setup
raa run
```

## 📁 Project Structure

```
ra/
├── README.md
├── LICENSE
├── pyproject.toml
├── docker-compose.yml
├── .env.example
│
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI entrypoint
│   │   ├── agents/              # Agent runtime, skill loader, MCP client
│   │   ├── chat/                # Conversation engine
│   │   ├── research/            # Deep research pipeline
│   │   ├── email/               # IMAP/SMTP + AI triage
│   │   ├── calendar/            # CalDAV sync, reminders
│   │   ├── memory/              # Vector store, session search, constitution
│   │   ├── workflows/           # Workflow engine + trigger system
│   │   └── integrations/        # Web, Git, Notion, Slack, etc.
│   ├── tests/
│   └── alembic/                 # DB migrations (SQLAlchemy)
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── Chat/
│   │   │   ├── Sidebar/
│   │   │   ├── CommandPalette/
│   │   │   └── Settings/
│   │   ├── hooks/               # React hooks, state management
│   │   ├── styles/              # Solar theme tokens
│   │   └── App.tsx
│   ├── public/
│   │   └── logo.svg              # Ankh + sun
│   └── package.json
│
├── desktop/
│   ├── src/
│   │   ├── main/               # Electron main process
│   │   ├── renderer/           # Frontend integration
│   │   └── native/             # OS sandbox bridges
│   └── build/
│
├── skills/
│   ├── core/                   # System prompts, tool configs
│   ├── community/              # User-contributed skills
│   └── templates/              # Workflow templates
│
└── docs/
    ├── setup/
    ├── skills/
    └── architecture.md
```

## 🤝 Contributing

Contributions, issues, and feature requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## 📄 License

AGPL-3.0-or-later — free as the sun.
