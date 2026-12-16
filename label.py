"""
Label the emails yourself before running any model.

  python label.py

Shows each email in turn. Type p for phishing or l for legitimate, then Enter.
Press Enter on its own to keep an existing label. Saves after every answer,
so you can stop and carry on later.
"""

import json
from pathlib import Path

DATA = Path(__file__).parent / "emails.jsonl"
rows = [json.loads(l) for l in DATA.read_text(encoding="utf-8").splitlines() if l.strip()]


def save() -> None:
    DATA.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")


for i, r in enumerate(rows, 1):
    print("\n" + "=" * 70)
    print(f"{r['id']}  ({i} of {len(rows)})   current label: {r['label'] or '-'}")
    print("-" * 70)
    print(r["email"])
    print("-" * 70)
    while True:
        a = input("Phishing (p) or legitimate (l)? ").strip().lower()
        if a == "" and r["label"]:
            break
        if a in ("p", "l"):
            r["label"] = "phishing" if a == "p" else "legitimate"
            save()
            break
        print("Type p or l.")

done = sum(1 for r in rows if r["label"])
print(f"\nDone. {done} of {len(rows)} labelled. Now compare with PHISH-ANSWER-KEY.md.")
