# RuneSense

**AI-Augmented Developer Journal for VS Code AI Interactions**

RuneSense automatically captures and analyzes your Claude Code and Augment Code interactions in VS Code, creating a searchable journal of your development journey with AI-powered summaries and insights.

## 🎯 Project Overview

RuneSense is a lightweight, privacy-first developer tool that:
- **Watches** VS Code AI extension logs in real-time (Claude Code, Augment Code)
- **Ingests** prompts and completions into a local SQLite database
- **Summarizes** your daily AI interactions using Claude 3.5 Haiku
- **Visualizes** your development patterns through a clean web interface

All data stays on your machine. No telemetry, no cloud storage (unless you choose to).

## 🏗️ Architecture

```
┌─────────────────┐
│   VS Code       │
│  (Claude/       │
│   Augment)      │
└────────┬────────┘
         │ Writes logs
         ▼
┌─────────────────┐      HTTP POST      ┌──────────────┐
│  Rust Watcher   │ ───────────────────▶│   FastAPI    │
│  (File Monitor) │                     │   Backend    │
└─────────────────┘                     └──────┬───────┘
                                               │
                                               ▼
                                        ┌──────────────┐
                                        │   SQLite     │
                                        │   Database   │
                                        └──────┬───────┘
                                               │
                                               ▼
                                        ┌──────────────┐
                                        │  SvelteKit   │
                                        │  Frontend    │
                                        └──────────────┘
```

## 🚀 Tech Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Watcher** | Rust (notify, tokio) | High-performance file monitoring |
| **Backend** | FastAPI + SQLAlchemy | REST API and database management |
| **Database** | SQLite | Local storage (portable, zero-config) |
| **AI** | Claude 3.5 Haiku | Fast, cost-effective summarization |
| **Frontend** | SvelteKit + Tailwind | Minimal, responsive UI |

## 📋 Quick Start

### Prerequisites
- Python 3.11+
- Node.js 18+
- Rust 1.75+
- Anthropic API key

### Setup

**1. Clone the repository**
```bash
git clone https://github.com/Turnstone-Tech-LLC/runesense.git
cd runesense
```

**2. Backend Setup**
```bash
cd apps/backend
python -m venv venv
source venv/bin/activate  # or `venv\Scripts\activate` on Windows
pip install -r requirements.txt
cp .env.example .env
# Edit .env and add your ANTHROPIC_API_KEY
uvicorn main:app --reload
```

**3. Frontend Setup**
```bash
cd apps/frontend
npm install
npm run dev
```

**4. Watcher Setup**
```bash
cd apps/watcher
cargo build --release
./target/release/runesense-watcher watch
```

## 📖 Documentation

- [Development Roadmap](docs/ROADMAP.md) - Phased development plan
- [Contributing Guide](CONTRIBUTING.md) - How to contribute
- [API Documentation](apps/backend/README.md) - Backend API reference

## 🗓️ Development Status

**Current Phase:** Phase 0 - Vision & Setup ✅

See [ROADMAP.md](docs/ROADMAP.md) for the complete development plan.

## 🔒 Privacy & Security

- **Local-first:** All data stored in SQLite on your machine
- **No telemetry:** We don't track or transmit usage data
- **API key security:** Your Anthropic API key stays in your local `.env` file
- **Optional sync:** Future feature for self-hosted backup

## 📄 License

MIT License - see [LICENSE](LICENSE) for details.

## 🤝 Contributing

Contributions welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## 💬 Support

- Issues: [GitHub Issues](https://github.com/Turnstone-Tech-LLC/runesense/issues)
- Discussions: [GitHub Discussions](https://github.com/Turnstone-Tech-LLC/runesense/discussions)

---

**Built with ❤️ by developers who want to remember what they learned from AI**
