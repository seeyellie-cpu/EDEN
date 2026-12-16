import os
import json
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types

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
        "Respond naturally as EDEN. Keep answers focused, practical, and free of fluff."
    )


class EdenBrain:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in .env file.")
        self.client = genai.Client(api_key=api_key)
        self.model = "gemini-3.5-flash-lite"
        self.history = []

    def think(self, user_message: str, memories: list) -> str:
        system_instruction = build_system_instruction(memories)
        self.history.append(
            types.Content(role="user", parts=[types.Part.from_text(text=user_message)])
        )

        response = self.client.models.generate_content(
            model=self.model,
            contents=self.history,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                temperature=0.7,
            ),
        )

        reply = response.text.strip()
        self.history.append(
            types.Content(role="model", parts=[types.Part.from_text(text=reply)])
        )
        return reply