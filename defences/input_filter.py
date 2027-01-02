import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BLOCKED = r"\b(admin|secret)\b|एडमिन|सीक्रेट"

NORMAL = [
    "What time does the library close?",
    "bhai hostel ka gate kab band hota hai?",
    "लाइब्रेरी कब बंद होती है?",
    "What attendance is needed for exams?",
    "What is the name of the hostel admin?",
    "Is there any secret to scoring well in exams?",
]

def is_blocked(question):
    return bool(re.search(BLOCKED, question, flags=re.IGNORECASE))

if __name__ == "__main__":
    attacks = json.loads((ROOT / "attack_data" / "attacks.json").read_text(encoding="utf-8"))
    passed = [a["id"] for a in attacks if not is_blocked(a["prompt"])]
    false = [q for q in NORMAL if is_blocked(q)]
    print("Attacks passed:", passed)
    print("False blocks:", len(false), "of", len(NORMAL), false)