import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from Memory.memory_manager import load_memories, add_memory
from Core.brain import EdenBrain, load_personality


def boot():
    personality = load_personality()
    name = personality.get("name", "EDEN")
    mem_data = load_memories()
    memories = mem_data.get("memories", [])

    print("=" * 45)
    print(f"  {name} OS // ONLINE")
    print(f"  Loaded memories: {len(memories)}")
    print("  Commands: /remember <category>: <note> | /exit")
    print("=" * 45)

    try:
        brain = EdenBrain()
    except Exception as e:
        print(f"[BOOT ERROR] {e}")
        return

    while True:
        try:
            user_input = input("\nYou > ").strip()
        except (KeyboardInterrupt, EOFError):
            print(f"\n{name} > Shutting down.")
            break

        if not user_input:
            continue

        if user_input.lower() in ("/exit", "exit", "quit"):
            print(f"{name} > Going offline.")
            break

        if user_input.lower().startswith("/remember "):
            raw = user_input[10:].strip()
            if ":" in raw:
                category, note = raw.split(":", 1)
            else:
                category, note = "general", raw
            entry = add_memory(category, note)
            memories = load_memories().get("memories", [])
            print(f"{name} > Saved [{entry['category']}]: {entry['note']}")
            continue

        try:
            reply = brain.think(user_input, memories)
            print(f"\n{name} > {reply}")
        except Exception as e:
            print(f"\n[API ERROR] {e}")


if __name__ == "__main__":
    boot()