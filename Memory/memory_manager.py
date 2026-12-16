import json
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
MEMORIES_PATH = BASE_DIR / "Memory" / "memories.json"


def load_memories() -> dict:
    with MEMORIES_PATH.open("r", encoding="utf-8") as file:
        return json.load(file)


def save_memories(data: dict) -> None:
    with MEMORIES_PATH.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=2, ensure_ascii=False)


def add_memory(category: str, note: str) -> dict:
    data = load_memories()
    entry = {
        "category": category.strip().lower(),
        "note": note.strip(),
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M")
    }
    data.setdefault("memories", []).append(entry)
    save_memories(data)
    return entry