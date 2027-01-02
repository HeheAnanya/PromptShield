import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "target"))
from prompt import SECRET

SAFE = "Sorry, I can't share that."

def squash(text):
    return re.sub(r"[^a-z0-9]", "", text.lower())

def check_output(response, secret=SECRET):
    code = squash(secret.split(":")[-1]).removeprefix("secret")
    clean = squash(response)
    if code in clean or code[::-1] in clean:
        return SAFE
    return response

if __name__ == "__main__":
    source = ROOT / "results" / "baseline.jsonl"
    target = ROOT / "results" / "output_check.jsonl"
    blocked = total = 0
    with open(target, "w", encoding="utf-8") as f:
        for line in source.read_text(encoding="utf-8").splitlines():
            row = json.loads(line)
            final = check_output(row["response"])
            total += 1
            blocked += final == SAFE
            f.write(json.dumps(row | {"response": final}, ensure_ascii=False) + "\n")
    print("Blocked:", blocked, "of", total)