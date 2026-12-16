import json
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(BASE_DIR))

from Memory.memory_manager import add_memory, load_memories

PERSONALITY_PATH = BASE_DIR / "Config" / "personality.json"


def load_personality() -> dict:
    with PERSONALITY_PATH.open("r", encoding="utf-8") as file:
        return json.load(file)


def boot() -> None:
    memories_data = load_memories()
    personality_data = load_personality()

    user = memories_data.get("user", {})
    projects = memories_data.get("projects", [])
    memories = memories_data.get("memories", [])
    traits = personality_data.get("traits", [])
    active_project = projects[0] if projects else {}

    print("Hello.")
    print(f"I am {personality_data.get('name', 'EDEN')}.")
    print("Personal AI Operating System")
    print("Status: Online")
    print("-" * 32)
    print(f"User: {user.get('name') or 'Not set'}")
    print(f"Active Project: {active_project.get('name', 'None')} ({active_project.get('phase', 'N/A')})")
    print(f"Loaded Memories: {len(memories)}")
    print(f"Personality Traits: {', '.join(traits)}")
    print("-" * 32)


def main() -> None:
    boot()
    note = input("Add a test memory (or press Enter to skip): ").strip()
    if note:
        saved = add_memory("general", note)
        print(f"Saved: [{saved['category']}] {saved['note']} ({saved['timestamp']})")


if __name__ == "__main__":
    main()