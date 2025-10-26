# Contributing to RuneSense

Thank you for your interest in contributing to RuneSense! This guide will help you get started.

## 🚀 Quick Setup

### Prerequisites
Ensure you have the following installed:
- **Python 3.11+** (with `pip` and `venv`)
- **Node.js 18+** (with `npm`)
- **Rust 1.75+** (install via [rustup](https://rustup.rs/))
- **Git**
- **Anthropic API Key** (get one at [console.anthropic.com](https://console.anthropic.com))

### Initial Setup

1. **Fork and Clone**
   ```bash
   git clone https://github.com/YOUR_USERNAME/runesense.git
   cd runesense
   ```

2. **Backend Setup**
   ```bash
   cd apps/backend
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   cp .env.example .env
   # Edit .env and add your ANTHROPIC_API_KEY
   ```

3. **Frontend Setup**
   ```bash
   cd apps/frontend
   npm install
   ```

4. **Watcher Setup**
   ```bash
   cd apps/watcher
   cargo build
   ```

### Running the Development Environment

**Terminal 1 - Backend:**
```bash
cd apps/backend
source venv/bin/activate
uvicorn main:app --reload --port 8000
```

**Terminal 2 - Frontend:**
```bash
cd apps/frontend
npm run dev
```

**Terminal 3 - Watcher:**
```bash
cd apps/watcher
cargo run -- watch
```

Visit `http://localhost:5173` to see the frontend.

---

## 📁 Project Structure

```
runesense/
├── apps/
│   ├── backend/          # FastAPI + SQLite backend
│   │   ├── main.py       # FastAPI app entry point
│   │   ├── models.py     # SQLAlchemy models
│   │   ├── database.py   # Database configuration
│   │   ├── schemas.py    # Pydantic schemas
│   │   └── requirements.txt
│   ├── frontend/         # SvelteKit frontend
│   │   ├── src/
│   │   │   ├── routes/   # SvelteKit routes
│   │   │   └── lib/      # Shared components/utils
│   │   ├── package.json
│   │   └── svelte.config.js
│   └── watcher/          # Rust file watcher
│       ├── src/
│       │   └── main.rs   # CLI entry point
│       └── Cargo.toml
├── docs/
│   └── ROADMAP.md
├── README.md
└── CONTRIBUTING.md (this file)
```

---

## 🛠️ Development Guidelines

### Code Style

**Python (Backend):**
- Follow [PEP 8](https://peps.python.org/pep-0008/)
- Use type hints where possible
- Format with `black` (optional but recommended)
- Lint with `ruff` or `flake8` (optional)

**TypeScript (Frontend):**
- Follow project's ESLint configuration
- Use TypeScript strict mode
- Format with Prettier (automatic via `npm run format`)

**Rust (Watcher):**
- Follow [Rust API Guidelines](https://rust-lang.github.io/api-guidelines/)
- Run `cargo fmt` before committing
- Run `cargo clippy` to catch common mistakes

### Commit Messages

Use conventional commits format:
```
feat: add search functionality to frontend
fix: handle empty log files in watcher
docs: update API documentation
refactor: simplify database query logic
test: add unit tests for log parser
```

### Branch Naming

- `feat/description` - New features
- `fix/description` - Bug fixes
- `docs/description` - Documentation updates
- `refactor/description` - Code refactoring

---

## 🧪 Testing

### Backend Tests
```bash
cd apps/backend
pytest
```

### Frontend Tests
```bash
cd apps/frontend
npm run test
```

### Watcher Tests
```bash
cd apps/watcher
cargo test
```

*(Note: Test suites are not yet implemented in Phase 0. Contributions welcome!)*

---

## 📝 Making Changes

### 1. Create a Feature Branch
```bash
git checkout -b feat/my-awesome-feature
```

### 2. Make Your Changes
- Write clear, concise code
- Add comments for complex logic
- Update documentation if needed

### 3. Test Your Changes
- Manually test all three components
- Ensure existing functionality still works
- Add tests if applicable (future)

### 4. Commit Your Changes
```bash
git add .
git commit -m "feat: add my awesome feature"
```

### 5. Push and Create a PR
```bash
git push origin feat/my-awesome-feature
```

Then open a Pull Request on GitHub with:
- Clear description of changes
- Screenshots/GIFs for UI changes
- Link to related issues (if any)

---

## 🐛 Reporting Issues

### Before Submitting an Issue
- Check if the issue already exists
- Ensure you're using the latest version
- Try to reproduce the issue

### Issue Template
```markdown
**Description:**
A clear description of the issue.

**Steps to Reproduce:**
1. Start the backend
2. Run the watcher
3. See error...

**Expected Behavior:**
What you expected to happen.

**Actual Behavior:**
What actually happened.

**Environment:**
- OS: macOS 14.5 / Windows 11 / Ubuntu 22.04
- Python: 3.11.5
- Node.js: 18.17.0
- Rust: 1.75.0

**Logs:**
```
Paste relevant logs here
```
```

---

## 💡 Feature Requests

We welcome feature requests! Please:
1. Check if the feature is already in the [ROADMAP.md](docs/ROADMAP.md)
2. Open a GitHub Discussion to gauge interest
3. If there's consensus, create a detailed issue

---

## 🎯 Good First Issues

Looking for where to start? Check issues labeled:
- `good first issue` - Perfect for newcomers
- `help wanted` - We'd love contributions here
- `documentation` - Improve our docs

### Ideas for First Contributions:
- Add more log source parsers (e.g., Cody, GitHub Copilot)
- Improve error messages
- Add loading states to the frontend
- Write unit tests
- Improve documentation
- Add Docker support

---

## 📚 Useful Resources

### Project Resources
- [ROADMAP.md](docs/ROADMAP.md) - Development plan
- [GitHub Issues](https://github.com/Turnstone-Tech-LLC/runesense/issues)
- [GitHub Discussions](https://github.com/Turnstone-Tech-LLC/runesense/discussions)

### Technology Documentation
- [FastAPI Docs](https://fastapi.tiangolo.com/)
- [SvelteKit Docs](https://kit.svelte.dev/)
- [Rust Book](https://doc.rust-lang.org/book/)
- [SQLAlchemy Docs](https://docs.sqlalchemy.org/)
- [Anthropic API Docs](https://docs.anthropic.com/)

---

## 🤝 Code of Conduct

### Our Standards
- Be respectful and inclusive
- Provide constructive feedback
- Focus on what's best for the community
- Show empathy towards others

### Unacceptable Behavior
- Harassment or discriminatory language
- Trolling or personal attacks
- Publishing others' private information
- Other conduct inappropriate in a professional setting

### Enforcement
Violations can be reported to the project maintainers. All complaints will be reviewed and investigated promptly and fairly.

---

## 📞 Getting Help

- **Questions:** Open a GitHub Discussion
- **Bugs:** Create a GitHub Issue
- **Security:** Email security concerns privately (see README for contact)

---

## 🎉 Recognition

Contributors will be:
- Listed in the README (future)
- Mentioned in release notes
- Forever appreciated by the community

---

Thank you for contributing to RuneSense! 🚀
