# EDEN — Personal AI Operating System

EDEN is a lightweight, persistent personal AI agent built in Python under a $0 budget constraint.

## Current Milestone
- **Phase 1 (Complete):** Core boot loader, modular JSON memory engine (`Memory/memory_manager.py`), and externalized personality configuration (`Config/personality.json`).
- **Next — Phase 2:** Interactive Conversation Engine with memory-aware responses.

## Folder Structure
- `Core/` — Entry point and core orchestration (`eden.py`)
- `Memory/` — Persistent memory storage (`memories.json`) and manager (`memory_manager.py`)
- `Config/` — Personality matrix and system settings (`personality.json`)
- `Actions/`, `Projects/`, `Voice/`, `Vision/`, `Logs/`, `Assets/` — Reserved modules for upcoming phases

## How to Run
```bash
python Core/eden.py