import json
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
TASKS_FILE = BASE_DIR / "Memory" / "tasks.json"


def _load_tasks() -> list:
    if not TASKS_FILE.exists():
        return []
    try:
        with open(TASKS_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data.get("tasks", []) if isinstance(data, dict) else []
    except Exception:
        return []


def _save_tasks(tasks: list) -> None:
    TASKS_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(TASKS_FILE, "w", encoding="utf-8") as f:
        json.dump({"tasks": tasks}, f, indent=2)


def add_task(title: str, category: str = "general", due: str = "") -> str:
    """Add a new task, study goal, or reminder to the user's persistent task list."""
    tasks = _load_tasks()
    task_id = max([t.get("id", 0) for t in tasks], default=0) + 1
    entry = {
        "id": task_id,
        "title": title.strip(),
        "category": category.strip().lower() or "general",
        "due": due.strip(),
        "done": False,
        "created_at": datetime.now().isoformat(timespec="seconds"),
    }
    tasks.append(entry)
    _save_tasks(tasks)
    due_part = f" (due: {entry['due']})" if entry["due"] else ""
    return f"Added task #{task_id} [{entry['category']}]: {entry['title']}{due_part}"


def list_tasks(include_done: bool = False) -> str:
    """List current tasks and study goals. By default shows only pending tasks unless include_done is True."""
    tasks = _load_tasks()
    filtered = tasks if include_done else [t for t in tasks if not t.get("done")]
    if not filtered:
        return "No pending tasks." if not include_done else "No tasks recorded yet."
    lines = []
    for t in filtered:
        status = "[x]" if t.get("done") else "[ ]"
        due_part = f" | due: {t['due']}" if t.get("due") else ""
        lines.append(f"#{t['id']} {status} [{t.get('category', 'general')}] {t['title']}{due_part}")
    return "\n".join(lines)


def complete_task(task_id: int) -> str:
    """Mark a task as completed by its numeric ID."""
    tasks = _load_tasks()
    for t in tasks:
        if t.get("id") == task_id:
            t["done"] = True
            t["completed_at"] = datetime.now().isoformat(timespec="seconds")
            _save_tasks(tasks)
            return f"Completed task #{task_id}: {t['title']}"
    return f"Task #{task_id} not found."