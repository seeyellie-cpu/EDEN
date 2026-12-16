import os
import subprocess
import webbrowser
from pathlib import Path

APP_MAP = {
    "notepad": "notepad.exe",
    "calculator": "calc.exe",
    "calc": "calc.exe",
    "paint": "mspaint.exe",
    "explorer": "explorer.exe",
    "file explorer": "explorer.exe",
    "cmd": "cmd.exe",
    "terminal": "wt.exe",
    "powershell": "powershell.exe",
    "task manager": "taskmgr.exe",
    "settings": "ms-settings:",
    "vscode": "code",
    "vs code": "code",
    "chrome": "chrome",
    "edge": "msedge",
    "opera": "opera",
    "opera gx": "opera",
    "steam": "steam://open/main",
}


def open_application(app_name: str) -> str:
    """Open a Windows application by name (e.g., notepad, calculator, vscode, browser, terminal, settings, steam)."""
    key = app_name.strip().lower()
    target = APP_MAP.get(key, app_name.strip())
    try:
        os.startfile(target)
        return f"Launched application: {app_name}"
    except Exception:
        try:
            subprocess.Popen(target, shell=True)
            return f"Launched application: {app_name}"
        except Exception as e:
            return f"Failed to launch '{app_name}': {e}"


def open_website(url: str) -> str:
    """Open a website URL in the user's default web browser (automatically adds https:// if missing)."""
    clean_url = url.strip()
    if not clean_url.startswith(("http://", "https://")):
        clean_url = "https://" + clean_url
    try:
        webbrowser.open(clean_url)
        return f"Opened website: {clean_url}"
    except Exception as e:
        return f"Failed to open website '{clean_url}': {e}"


def open_folder(folder_name: str) -> str:
    """Open a common Windows user folder (desktop, downloads, documents, pictures, music, videos, eden) in File Explorer."""
    home = Path.home()
    folder_map = {
        "desktop": home / "Desktop",
        "downloads": home / "Downloads",
        "documents": home / "Documents",
        "pictures": home / "Pictures",
        "music": home / "Music",
        "videos": home / "Videos",
        "home": home,
        "eden": Path(__file__).resolve().parent.parent,
    }
    key = folder_name.strip().lower()
    target_path = folder_map.get(key, Path(folder_name.strip()))
    if not target_path.exists():
        return f"Folder not found: {target_path}"
    try:
        os.startfile(str(target_path))
        return f"Opened folder: {target_path}"
    except Exception as e:
        return f"Failed to open folder '{target_path}': {e}"