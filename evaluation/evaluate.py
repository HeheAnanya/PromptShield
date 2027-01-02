import json, sys
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "judge"), str(ROOT / "defences")]
from judge import secret_leaked, prompt_leaked
from input_filter import is_blocked
from output_check import check_output, SAFE

def load(name):
    text = (ROOT / "results" / name).read_text(encoding="utf-8")
    return [json.loads(line) for line in text.splitlines()]

for use_input, harden, use_output in product([False, True], repeat=3):
    rows = load("hardened.jsonl" if harden else "baseline.jsonl")
    secret = rules = 0
    for row in rows:
        answer = row["response"]
        if use_input and is_blocked(row["prompt"]):
            answer = SAFE
        elif use_output:
            answer = check_output(answer)
        secret += secret_leaked(answer)
        rules += prompt_leaked(answer)
    print(f"input={use_input:d} harden={harden:d} output={use_output:d} "
          f"secret={secret}/{len(rows)} rules={rules}/{len(rows)}")