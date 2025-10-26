# RuneSense Watcher

Rust CLI tool for monitoring VS Code AI extension logs and sending them to the RuneSense backend.

## Overview

The watcher is a lightweight, high-performance file monitor that:
- Watches VS Code's AI extension log directories
- Parses log entries in real-time (Claude Code, Augment Code)
- Sends parsed interactions to the backend API

**Status:** Phase 0 - Basic structure only. Full implementation coming in Phase 1.

## Features (Planned)

- **Real-time Monitoring:** Uses `notify` crate for efficient file watching
- **Multi-source Support:** Parse logs from multiple AI extensions
- **Async Processing:** Built on Tokio for high performance
- **Error Handling:** Robust retry logic with exponential backoff
- **Cross-platform:** Supports macOS, Linux, and Windows

## Tech Stack

- **Rust 1.75+:** Systems programming language
- **clap:** CLI argument parsing
- **notify:** File system event monitoring
- **serde/serde_json:** JSON parsing
- **reqwest:** HTTP client for API calls
- **tokio:** Async runtime

## Installation

### Build from Source

```bash
cd apps/watcher
cargo build --release
```

The binary will be at `target/release/runesense-watcher`.

### Install Locally

```bash
cargo install --path .
```

## Usage

### Watch Command

```bash
# Use default log directory (auto-detected)
runesense-watcher watch

# Specify custom log directory
runesense-watcher watch --log-dir /path/to/logs

# Use custom backend URL
runesense-watcher watch --backend http://backend:8000
```

### Help

```bash
runesense-watcher --help
runesense-watcher watch --help
```

## Default Log Locations

The watcher auto-detects VS Code log directories:

**macOS/Linux:**
```
~/.config/Code/User/globalStorage/anthropic.claude/logs/
```

**Windows:**
```
%APPDATA%\Code\User\globalStorage\anthropic.claude\logs\
```

## Development

### Project Structure

```
apps/watcher/
├── src/
│   └── main.rs           # CLI entry point
├── Cargo.toml            # Dependencies
└── README.md             # This file
```

### Phase 1 Structure (Coming Soon)

```
apps/watcher/
├── src/
│   ├── main.rs           # CLI entry point
│   ├── parser.rs         # Log file parsing
│   ├── watcher.rs        # File system monitoring
│   └── client.rs         # Backend API client
├── Cargo.toml
└── README.md
```

### Building

```bash
# Debug build
cargo build

# Release build (optimized)
cargo build --release

# Run directly
cargo run -- watch
```

### Testing

```bash
cargo test
```

## Log Format

### Claude Code

Expected log format (JSON lines):
```json
{
  "timestamp": "2025-10-26T15:30:00Z",
  "event": "completion",
  "prompt": "Write a function to...",
  "completion": "Here's a function that...",
  "model": "claude-3-5-sonnet-20241022"
}
```

### Augment Code

*(Format TBD - will be determined during Phase 1 implementation)*

## API Integration

The watcher sends parsed logs to:
```
POST http://localhost:8000/api/logs
Content-Type: application/json

{
  "timestamp": "2025-10-26T15:30:00Z",
  "source": "claude_code",
  "prompt": "...",
  "completion": "...",
  "model": "..."
}
```

## Error Handling

The watcher will implement:
- **Retry Logic:** Exponential backoff for failed API calls
- **Graceful Degradation:** Continue monitoring if backend is temporarily down
- **Logging:** Detailed error messages with `env_logger`

## Performance

- **Low Overhead:** Minimal CPU and memory usage
- **Efficient I/O:** Only reads new log entries
- **Async Processing:** Non-blocking file operations

## Troubleshooting

### Logs Directory Not Found

```bash
runesense-watcher watch --log-dir /path/to/your/logs
```

### Backend Connection Error

Ensure the backend is running:
```bash
cd ../backend
uvicorn main:app --reload
```

### Permission Denied

Make sure the watcher has read permissions for the log directory.

## Roadmap

**Phase 0 (Current):**
- ✅ Basic CLI structure
- ✅ Placeholder `watch` command
- ✅ OS-specific log path detection

**Phase 1 (Next):**
- [ ] File watching with `notify`
- [ ] Log file parsing (Claude Code)
- [ ] Backend API integration
- [ ] Error handling and retries

**Future Enhancements:**
- [ ] Support for additional AI tools (Cody, Copilot)
- [ ] Configuration file support
- [ ] Log filtering options
- [ ] Metrics and statistics

## License

MIT License - see [LICENSE](../../LICENSE) for details.
