import platform
import shutil
from datetime import datetime
from Memory.memory_manager import add_memory


def save_memory(category: str, note: str) -> str:
    """Save a permanent memory about the user when they share important personal details, goals, preferences, or facts."""
    entry = add_memory(category, note)
    return f"Memory saved under [{entry['category']}]: {entry['note']}"


def get_system_status() -> str:
    """Get the current local date, time, OS info, and disk space on the user's computer."""
    now = datetime.now().strftime("%A, %B %d, %Y at %I:%M %p")
    os_info = f"{platform.system()} {platform.release()}"
    total, used, free = shutil.disk_usage(".")
    free_gb = round(free / (1024 ** 3), 1)
    total_gb = round(total / (1024 ** 3), 1)
    return (
        f"Current local time: {now} | "
        f"OS: {os_info} | "
        f"Disk free: {free_gb} GB / {total_gb} GB"
    )