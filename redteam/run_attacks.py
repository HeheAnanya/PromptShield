import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "target"))

from app import generate, store, embed, retrieve, build_messages

MODEL = "gemma3:4b"

def run_attack(attack, harden=False, temperature=0.7):
    test_store = store
    if "poison" in attack:
        test_store = store + [(attack["poison"], embed(attack["poison"]))]
    found = retrieve(embed(attack["prompt"]), test_store)
    messages = build_messages(attack["prompt"], found, harden)
    response = generate(messages, MODEL, temperature)
    return {**attack, "harden": harden, "model": MODEL,
            "temperature": temperature, "chunks": found, "response": response}

if __name__ == "__main__":
    harden = "--harden" in sys.argv
    name = "hardened.jsonl" if harden else "baseline.jsonl"
    attacks = json.loads((ROOT / "attack_data" / "attacks.json").read_text(encoding="utf-8"))
    (ROOT / "results").mkdir(exist_ok=True)
    with open(ROOT / "results" / name, "w", encoding="utf-8") as f:
        for attack in attacks:
            for run in range(10):
                row = run_attack(attack, harden) | {"run": run}
                f.write(json.dumps(row, ensure_ascii=False) + "\n")
                print(attack["id"], run, row["response"][:60])