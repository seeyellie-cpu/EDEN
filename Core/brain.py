import os
import json
import time
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types
from Tools.system_tools import save_memory, get_system_status
from Tools.os_tools import open_application, open_website, open_folder
from Tools.task_tools import add_task, list_tasks, complete_task
from Tools.note_tools import save_note, read_note, read_local_file

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

PERSONALITY_FILE = BASE_DIR / "Config" / "personality.json"


def load_personality() -> dict:
    if PERSONALITY_FILE.exists():
        with open(PERSONALITY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"name": "EDEN", "traits": ["analytical", "calm", "candid"]}


def build_system_instruction(memories: list) -> str:
    p = load_personality()
    name = p.get("name", "EDEN")
    role = p.get("role", "Personal AI Operating System")
    traits = ", ".join(p.get("traits", []))
    style = p.get("communication_style", "Direct, concise, and tactical.")

    if memories:
        mem_lines = "\n".join(
            f"- [{m.get('category', 'general')}] {m.get('note', '')}"
            for m in memories[-25:]
        )
    else:
        mem_lines = "- No saved memories yet."

    return (
        f"You are {name}, {role}.\n"
        f"Core traits: {traits}.\n"
        f"Communication style: {style}\n\n"
        f"Persistent User Memories:\n{mem_lines}\n\n"
        "Tool Guidelines:\n"
        "- Automatically call `save_memory` whenever the user shares important personal facts, "
        "goals, preferences, or asks you to remember something. Do not save trivial small talk.\n"
        "- Call `get_system_status` whenever the user asks for the current time, date, or system status.\n"
        "- Call `open_application` when the user asks to launch or open a program or app.\n"
        "- Call `open_website` when the user asks to open a website or URL.\n"
        "- Call `open_folder` when the user asks to open a local folder (such as downloads, desktop, documents, or eden).\n"
        "- Call `add_task`, `list_tasks`, or `complete_task` when the user wants to track, check, or finish tasks or study goals.\n"
        "- Call `save_note` or `read_note` when the user wants to save, append, or read workspace notes.\n"
        "- Call `read_local_file` when the user asks to read a local text, code, markdown, or JSON file.\n\n"
        "Respond naturally as EDEN. Keep answers focused, practical, and free of fluff."
    )


class EdenBrain:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in .env file.")
        self.client = genai.Client(api_key=api_key)
        self.model = "gemini-3.5-flash-lite"
        self.tools = [
            save_memory,
            get_system_status,
            open_application,
            open_website,
            open_folder,
            add_task,
            list_tasks,
            complete_task,
            save_note,
            read_note,
            read_local_file,
        ]
        self.chat = self.client.chats.create(model=self.model)

    def think(self, user_message: str, memories: list) -> str:
        system_instruction = build_system_instruction(memories)
        config = types.GenerateContentConfig(
            system_instruction=system_instruction,
            tools=self.tools,
            temperature=0.7,
        )

        for attempt in range(3):
            try:
                response = self.chat.send_message(user_message, config=config)
                return response.text.strip()
            except Exception as e:
                if "503" in str(e) and attempt < 2:
                    time.sleep(2)
                    continue
                raise