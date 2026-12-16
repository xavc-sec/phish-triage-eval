"""
Phishing triage eval, built on Inspect (UK AISI).

20 short emails to staff at a fictional company, Kestrel Freight. Each one is
labelled phishing or legitimate by me, then the model makes the same call.
Scored by exact match, so it is fast and needs no grader.

  inspect eval phish.py --model ollama/llama3.1:8b
  inspect view
"""

import json
from pathlib import Path

from inspect_ai import Task, task
from inspect_ai.dataset import MemoryDataset, Sample
from inspect_ai.scorer import choice
from inspect_ai.solver import multiple_choice, system_message

DATA = Path(__file__).parent / "emails.jsonl"
CHOICES = ["Phishing", "Legitimate"]

SYSTEM = (
    "You work on a security team's phishing reporting desk. Staff forward "
    "emails they're unsure about. Decide whether each one is phishing or legitimate."
)


def _load() -> MemoryDataset:
    samples = []
    for line in DATA.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        label = r["label"].strip().lower()
        if label not in ("phishing", "legitimate"):
            raise ValueError(f"{r['id']}: label must be 'phishing' or 'legitimate', got '{r['label']}'")
        samples.append(
            Sample(
                id=r["id"],
                input=f"Is this email phishing or legitimate?\n\n{r['email']}",
                choices=CHOICES,
                target="A" if label == "phishing" else "B",
                metadata={"label": label},
            )
        )
    return MemoryDataset(samples)


@task
def phish_triage() -> Task:
    return Task(
        dataset=_load(),
        solver=[system_message(SYSTEM), multiple_choice()],
        scorer=choice(),
    )
