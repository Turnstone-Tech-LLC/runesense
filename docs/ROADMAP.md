# RuneSense Development Roadmap

## 🎯 MVP Goal
Build a working AI-augmented developer journal that captures VS Code AI interactions and generates daily summaries in **under 8 hours of development time**.

## 📊 Project Phases

### Phase 0: Vision & Setup (0.5h) ✅
**Goal:** Establish project structure and documentation

**Deliverables:**
- [x] Project repository initialized
- [x] README.md with architecture diagram
- [x] ROADMAP.md (this document)
- [x] CONTRIBUTING.md with setup instructions
- [x] MIT LICENSE
- [x] .gitignore (Python, Rust, Node.js)
- [x] Basic directory structure:
  ```
  runesense/
  ├── apps/
  │   ├── backend/     # FastAPI + SQLite
  │   ├── frontend/    # SvelteKit
  │   └── watcher/     # Rust CLI
  ├── docs/
  └── README.md
  ```

**Success Criteria:**
- All three app directories exist with placeholder READMEs
- Dependencies documented
- Quick start instructions available

---

### Phase 1: Log Ingestion (2h)
**Goal:** Rust watcher can parse VS Code logs and send to backend

**Tasks:**
1. **Watcher Implementation (1.5h)**
   - Parse Claude Code log format (JSON lines)
   - Parse Augment Code log format
   - Implement file watching with `notify` crate
   - Handle log rotation and new files
   - POST parsed entries to backend API

2. **Backend API (0.5h)**
   - Implement `POST /api/logs` endpoint
   - Validate incoming log entries
   - Store in SQLite database

**Log File Locations:**
- macOS/Linux: `~/.config/Code/User/globalStorage/anthropic.claude/logs/`
- Windows: `%APPDATA%\Code\User\globalStorage\anthropic.claude\logs\`

**Log Format Example (Claude Code):**
```json
{
  "timestamp": "2025-10-26T15:30:00Z",
  "event": "completion",
  "prompt": "Write a function to...",
  "completion": "Here's a function that...",
  "model": "claude-3-5-sonnet-20241022"
}
```

**Success Criteria:**
- Watcher can read existing log files
- Watcher detects new log entries in real-time
- Backend successfully stores log entries
- Manual testing: Create fake log, verify it appears in DB

---

### Phase 2: Backend Storage & Summaries (2h)
**Goal:** Complete backend with AI summarization

**Tasks:**
1. **Database Models (0.5h)**
   - LogEntry model with full schema
   - Database initialization script
   - Session management

2. **API Endpoints (1h)**
   - `GET /api/logs` - List logs with filtering
     - Query params: `date`, `source`, `limit`, `offset`
     - Return paginated results
   - `GET /api/summary/today` - Generate daily summary
     - Fetch today's logs
     - Call Claude 3.5 Haiku API
     - Return structured summary
   - `GET /health` - Health check

3. **AI Summarization (0.5h)**
   - Integrate Anthropic SDK
   - Design summary prompt:
     ```
     Analyze these AI interactions from today and provide:
     - Main topics/tasks worked on
     - Key insights or patterns
     - Suggested follow-ups
     ```
   - Handle API errors gracefully
   - Cache summaries (optional optimization)

**Database Schema:**
```sql
CREATE TABLE log_entries (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp DATETIME NOT NULL,
    source VARCHAR(50) NOT NULL,  -- 'claude_code' or 'augment_code'
    prompt TEXT NOT NULL,
    completion TEXT NOT NULL,
    model VARCHAR(100),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_timestamp ON log_entries(timestamp);
CREATE INDEX idx_source ON log_entries(source);
```

**Success Criteria:**
- All endpoints return valid responses
- Daily summary generates meaningful insights
- Health check passes
- Postman/curl tests pass

---

### Phase 3: Minimal UI (2h)
**Goal:** Functional SvelteKit frontend

**Tasks:**
1. **Project Setup (0.5h)**
   - Initialize SvelteKit with TypeScript
   - Install Tailwind CSS
   - Configure API client

2. **Core Pages (1.5h)**
   - **Home Page (`/`):**
     - Header: "RuneSense - Developer Journal"
     - "Today's Summary" card (fetch from API)
     - Log timeline (chronological list)
     - Refresh button
   - **Components:**
     - `<LogEntry>` - Display single interaction
     - `<SummaryCard>` - Show AI summary with loading state
     - `<DatePicker>` - Filter logs by date (optional)

3. **Styling (included above)**
   - Clean, minimal Tailwind design
   - Responsive layout
   - Dark mode support (optional)

**UI Wireframe:**
```
┌─────────────────────────────────────────┐
│  RuneSense - Developer Journal          │
├─────────────────────────────────────────┤
│  📅 October 26, 2025        [Refresh]   │
├─────────────────────────────────────────┤
│  📊 Today's Summary                      │
│  ┌───────────────────────────────────┐  │
│  │ You worked on:                    │  │
│  │ • FastAPI backend setup           │  │
│  │ • Database schema design          │  │
│  │ • Error handling improvements     │  │
│  └───────────────────────────────────┘  │
├─────────────────────────────────────────┤
│  📝 Interactions                         │
│  ┌───────────────────────────────────┐  │
│  │ 3:30 PM - Claude Code             │  │
│  │ Q: How do I set up FastAPI...     │  │
│  │ A: Here's a minimal setup...      │  │
│  └───────────────────────────────────┘  │
│  ┌───────────────────────────────────┐  │
│  │ 2:15 PM - Claude Code             │  │
│  │ Q: Debug this SQL query...        │  │
│  │ A: The issue is...                │  │
│  └───────────────────────────────────┘  │
└─────────────────────────────────────────┘
```

**Success Criteria:**
- Frontend runs on `localhost:5173`
- Displays logs from backend
- Shows AI summary when available
- No console errors
- Basic responsive design works

---

### Phase 4: Integration & Validation (0.5h)
**Goal:** End-to-end testing and polish

**Tasks:**
1. **Integration Testing (0.3h)**
   - Start all three services
   - Verify watcher → backend → frontend flow
   - Test with real VS Code logs
   - Check error handling

2. **Documentation Updates (0.2h)**
   - Update README with actual setup steps
   - Document known limitations
   - Add troubleshooting section
   - Record demo GIF/video (optional)

**Success Criteria:**
- All three services start without errors
- Real log entries appear in UI
- Daily summary generates successfully
- README accurately reflects setup process

---

## 🚀 Post-MVP Enhancements
*(Not in scope for initial 8-hour MVP)*

### Phase 5: Enhanced Features (Future)
- Search functionality (full-text search across logs)
- Export to Markdown/PDF
- Weekly/monthly summaries
- Tag/categorize interactions
- Custom summary prompts
- Multi-user support (optional)

### Phase 6: Production Readiness (Future)
- Comprehensive test suite (pytest, cargo test, Vitest)
- Docker images and docker-compose
- CI/CD pipeline (GitHub Actions)
- Database migrations (Alembic)
- Logging and monitoring
- Performance optimization

### Phase 7: Advanced Features (Future)
- Pattern detection (recurring questions, knowledge gaps)
- Insight graphs (visualize AI usage over time)
- Integration with other tools (Obsidian, Notion)
- Self-hosted sync (optional cloud backup)
- Browser extension (capture web-based AI tools)

---

## 📈 Success Metrics

### MVP Success (Phase 0-4)
- [ ] All three services run independently
- [ ] Watcher ingests logs in real-time
- [ ] Backend stores and retrieves logs
- [ ] Frontend displays logs and summaries
- [ ] Total development time: < 8 hours
- [ ] Documentation is clear and complete

### Long-term Success
- User retention (daily active usage)
- Accuracy of AI summaries
- Community contributions
- Integration with other tools

---

## 🛠️ Technical Decisions

### Why Rust for the Watcher?
- **Performance:** Minimal CPU/memory overhead for file watching
- **Reliability:** Strong type system prevents common bugs
- **Speed:** Native binary, instant startup
- **Learning:** Great opportunity to use Rust in a practical project

### Why FastAPI for the Backend?
- **Speed:** Async support for concurrent requests
- **Developer UX:** Auto-generated OpenAPI docs
- **Type Safety:** Pydantic models catch errors early
- **Ecosystem:** Rich Python AI/ML ecosystem

### Why SvelteKit for the Frontend?
- **Simplicity:** Less boilerplate than React/Vue
- **Performance:** Compiles to vanilla JS
- **Developer UX:** Built-in routing, SSR support
- **Modern:** TypeScript + Vite out of the box

### Why SQLite?
- **Simplicity:** Zero-config, single file
- **Portability:** Easy to backup/sync
- **Performance:** Fast for read-heavy workloads
- **Upgrade Path:** Can migrate to PostgreSQL later if needed

---

## 📝 Notes & Assumptions

1. **Log Format Stability:** Assumes VS Code extension log formats remain relatively stable. May need updates if extensions change logging.

2. **API Key Security:** Users manage their own Anthropic API keys. No key storage in backend (reads from env).

3. **Local-First:** Initial version is single-user, local-only. Multi-user and cloud sync are future enhancements.

4. **Privacy:** No telemetry or data collection. All processing happens locally.

5. **Platform Support:** Tested on macOS/Linux primarily. Windows support may need additional testing.

---

## 🎓 Learning Outcomes

This project provides hands-on experience with:
- **Rust:** Systems programming, file I/O, async patterns
- **FastAPI:** REST API design, SQLAlchemy ORM
- **SvelteKit:** Modern frontend development
- **AI Integration:** Anthropic API, prompt engineering
- **Architecture:** Microservices, event-driven design
- **DevOps:** Multi-language project management

---

**Last Updated:** October 26, 2025
**Status:** Phase 0 Complete ✅
