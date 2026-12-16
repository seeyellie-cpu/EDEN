import re
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
NOTES_DIR = BASE_DIR / "Notes"

TEXT_EXTENSIONS = {
    ".txt",
    ".md",
    ".py",
    ".json",
    ".csv",
    ".log",
    ".html",
    ".css",
    ".js",
    ".yaml",
    ".yml",
    ".toml",
    ".ini",
}


def _safe_slug(title: str) -> str:
    cleaned = re.sub(r"[^a-zA-Z0-9_-]+", "_", title.strip().lower()).strip("_")
    return cleaned or "untitled_note"


def save_note(title: str, content: str, append: bool = True) -> str:
    """Save or append a quick note to a markdown file inside EDEN's Notes folder."""
    NOTES_DIR.mkdir(parents=True, exist_ok=True)
    filename = f"{_safe_slug(title)}.md"
    filepath = NOTES_DIR / filename
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")

    block = f"### {timestamp}\n{content.strip()}\n\n"
    mode = "a" if (append and filepath.exists()) else "w"
    with open(filepath, mode, encoding="utf-8") as f:
        if mode == "w":
            f.write(f"# {title.strip()}\n\n")
        f.write(block)

    action = "Appended to" if mode == "a" else "Created"
    return f"{action} note 'Notes/{filename}'."


def read_note(title_or_file: str) -> str:
    """Read a note from EDEN's Notes folder by title or filename."""
    if not NOTES_DIR.exists():
        return "Notes folder does not exist yet."

    raw = title_or_file.strip()
    candidates = [
        NOTES_DIR / raw,
        NOTES_DIR / f"{raw}.md",
        NOTES_DIR / f"{_safe_slug(raw)}.md",
    ]
    for path in candidates:
        if path.exists() and path.is_file():
            text = path.read_text(encoding="utf-8", errors="replace")
            if len(text) > 4000:
                return text[:4000] + "\n... [truncated at 4,000 chars]"
            return text or "(Empty note)"

    available = [p.name for p in NOTES_DIR.iterdir() if p.is_file()]
    avail_str = ", ".join(available) if available else "none"
    return f"Note matching '{title_or_file}' not found. Available notes: {avail_str}"


def read_local_file(file_path: str) -> str:
    """Read a local text, code, markdown, or JSON file safely (blocks .env and binary files)."""
    target = Path(file_path.strip().strip('"').strip("'"))
    if not target.is_absolute():
        target = BASE_DIR / target

    try:
        resolved = target.resolve()
    except Exception as e:
        return f"Invalid path '{file_path}': {e}"

    if resolved.name == ".env" or resolved.suffix.lower() == ".env":
        return "Access denied: reading .env files is blocked for security."

    if not resolved.exists() or not resolved.is_file():
        return f"File not found: {resolved}"

    if resolved.suffix.lower() not in TEXT_EXTENSIONS:
        return (
            f"Unsupported file type '{resolved.suffix or 'unknown'}'. "
            f"Supported text formats: {', '.join(sorted(TEXT_EXTENSIONS))}"
        )

    size_bytes = resolved.stat().st_size
    if size_bytes > 200_000:
        return f"File is too large ({round(size_bytes / 1024, 1)} KB). Limit is 200 KB."

    content = resolved.read_text(encoding="utf-8", errors="replace")
    if len(content) > 6000:
        return content[:6000] + "\n... [truncated at 6,000 chars]"
    return content or "(Empty file)"