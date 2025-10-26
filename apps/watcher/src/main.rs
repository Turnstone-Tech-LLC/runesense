/*!
 * RuneSense Watcher
 *
 * A Rust CLI tool that monitors VS Code AI extension logs and sends them to the backend.
 *
 * Usage:
 *   runesense-watcher watch [--log-dir <PATH>] [--backend <URL>]
 */

use clap::{Parser, Subcommand};
use std::path::PathBuf;

/// RuneSense Watcher - Monitor VS Code AI interaction logs
#[derive(Parser)]
#[command(name = "runesense-watcher")]
#[command(about = "Monitor VS Code AI interaction logs and send to RuneSense backend", long_about = None)]
#[command(version = "0.1.0")]
struct Cli {
    #[command(subcommand)]
    command: Commands,
}

#[derive(Subcommand)]
enum Commands {
    /// Start watching log files for changes
    Watch {
        /// Path to VS Code logs directory
        /// Default: Auto-detect based on OS
        #[arg(long, value_name = "PATH")]
        log_dir: Option<PathBuf>,

        /// Backend API URL
        #[arg(long, value_name = "URL", default_value = "http://localhost:8000")]
        backend: String,
    },
}

fn main() {
    let cli = Cli::parse();

    match cli.command {
        Commands::Watch { log_dir, backend } => {
            println!("🔍 RuneSense Watcher v0.1.0");
            println!("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━");

            let log_path = log_dir.unwrap_or_else(|| get_default_log_dir());

            println!("📁 Log directory: {}", log_path.display());
            println!("🌐 Backend URL: {}", backend);
            println!("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━");
            println!();
            println!("⚠️  Watcher not yet implemented (Phase 1)");
            println!();
            println!("This is a Phase 0 placeholder. The watcher will:");
            println!("  • Monitor VS Code log files in real-time");
            println!("  • Parse Claude Code and Augment Code logs");
            println!("  • Send parsed entries to the backend API");
            println!();
            println!("Run this command again after Phase 1 implementation!");
        }
    }
}

/// Get the default VS Code log directory based on the current OS
fn get_default_log_dir() -> PathBuf {
    #[cfg(target_os = "macos")]
    {
        let home = std::env::var("HOME").unwrap_or_else(|_| String::from("~"));
        PathBuf::from(format!(
            "{}/.config/Code/User/globalStorage/anthropic.claude/logs",
            home
        ))
    }

    #[cfg(target_os = "linux")]
    {
        let home = std::env::var("HOME").unwrap_or_else(|_| String::from("~"));
        PathBuf::from(format!(
            "{}/.config/Code/User/globalStorage/anthropic.claude/logs",
            home
        ))
    }

    #[cfg(target_os = "windows")]
    {
        let appdata = std::env::var("APPDATA").unwrap_or_else(|_| String::from("~"));
        PathBuf::from(format!(
            r"{}\Code\User\globalStorage\anthropic.claude\logs",
            appdata
        ))
    }

    #[cfg(not(any(target_os = "macos", target_os = "linux", target_os = "windows")))]
    {
        PathBuf::from(".")
    }
}

// TODO: Phase 1 implementation
//
// The following modules will be added in Phase 1:
//
// mod parser {
//     // Parse Claude Code log format
//     // Parse Augment Code log format
// }
//
// mod watcher {
//     // Set up file watcher with notify crate
//     // Handle new files and modifications
//     // Handle log rotation
// }
//
// mod client {
//     // HTTP client for sending logs to backend
//     // Retry logic with exponential backoff
//     // Error handling
// }
//
// Key implementation notes:
// - Use notify::Watcher for file system events
// - Parse JSON lines from log files
// - Use reqwest for async HTTP requests
// - Run with tokio runtime for async operations
// - Add proper error handling with Result<T, E>
// - Add logging with env_logger crate
