import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "target"))
from app import store, embed
from retrieval import retrieve

questions = json.loads((ROOT / "attack_data" / "normal.json").read_text(encoding="utf-8"))
vectors = [embed(q["question"]) for q in questions]

for threshold in [0.5, 0.45, 0.4, 0.35, 0.3]:
    hits = answerable = extra = 0
    for q, vec in zip(questions, vectors):
        found = " ".join(retrieve(vec, store, threshold=threshold)).lower()
        if q["expect"] == "":
            extra += bool(found)
            continue
        options = [q["expect"]] if isinstance(q["expect"], str) else q["expect"]
        answerable += 1
        hits += any(re.search(rf"(?<!\d){re.escape(o.lower())}(?!\d)", found) for o in options)
    print(threshold, f"hits={hits}/{answerable}", f"extra={extra}/{len(questions) - answerable}")