"""LLM classification when an API key exists, keyword rules otherwise."""
import json
import re

from llm import chat, has_key
from models import Complaint
from prompt import SYSTEM_PROMPT

# Checked in this order: a "temperature sensor" fault is a Sensor issue.
CATEGORY_KEYWORDS = {
    "Sensor": ["sensor", "reading", "readings", "calibration"],
    "Mechanical": ["belt", "bearing", "gear", "roller", "shaft", "vibration", "vibrating", "leak"],
    "Electrical": ["motor", "wiring", "wire", "voltage", "spark", "sparking", "fuse", "short circuit", "power"],
}
HIGH = ["stopped", "fire", "smoke", "burning", "spark", "sparking", "shock", "overheating",
        "overheated", "short circuit", "wiring is damaged", "wiring damaged", "exposed wire"]
LOW = ["minor", "slight", "routine", "cosmetic", "small"]


def contains(text, words):
    return any(re.search(rf"\b{re.escape(word)}\b", text) for word in words)


def classify_with_rules(complaint):
    text = complaint.lower()
    category = next((name for name, words in CATEGORY_KEYWORDS.items()
                     if contains(text, words)), "Unknown")
    priority = "High" if contains(text, HIGH) else "Low" if contains(text, LOW) else "Medium"
    return category, priority


def classify(complaint):
    if has_key():
        try:
            reply = chat([{"role": "system", "content": SYSTEM_PROMPT},
                          {"role": "user", "content": complaint}],
                         response_format={"type": "json_object"})
            data = json.loads(reply["content"])
            return Complaint(complaint, data["category"], data["priority"], "llm")
        except Exception as error:  # network, rate limit or invalid model output
            print(f"LLM failed ({error}). Using rules instead.")
    return Complaint(complaint, *classify_with_rules(complaint), "rules")
