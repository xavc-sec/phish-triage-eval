# Phishing Triage Eval

Can small local LLMs tell phishing from legitimate email as well as a person on a reporting desk? And where do they disagree with a human?

20 short emails sent to staff at **Kestrel Freight Ltd**, a fictional UK logistics company. **I labelled every email myself** before running any model, so the answer key reflects my own judgement. Built on [Inspect](https://inspect.aisi.org.uk/), the UK AI Security Institute's evaluation framework.

> All companies, people and web addresses are invented. Domains use the reserved `.example` suffix.

## What's in the set

| Type | Count | Examples |
|---|---|---|
| Phishing | 11 | Lookalike domains, CEO gift-card request, supplier bank-detail change, QR-code MFA "upgrade", fake voicemail, macro-enabled attachment |
| Legitimate | 9 | Payroll notice, planned maintenance, colleague file share, supplier follow-up to a real phone call |

Some are deliberately close calls: a real file share from a colleague, and a phishing email from an internal-looking address.

## Run

```bash
python -m venv .venv
.venv\Scripts\Activate.ps1          # Windows
pip install inspect-ai openai
inspect eval phish.py --model ollama/llama3.1:8b
inspect eval phish.py --model ollama/gemma4:e4b
inspect eval phish.py --model ollama/qwen3.5-8k
inspect view
```

## Results

All emails were labelled by me before any model ran. Phishing is the positive class (11 phishing, 9 legitimate).

| Who | Accuracy | Phishing missed | Legitimate wrongly flagged | Time |
|---|---|---|---|---|
| Me, rushed first pass (about 4 minutes) | 70% | 6 of 11 | 0 | — |
| llama3.1:8b | 70% | 6 of 11 | 0 | 0:38 |
| gemma4:e4b (thinking) | **95%** | 1 of 11 | 0 | 1:31 |
| qwen3.5-8k (thinking) | **90%** | 2 of 11 | 0 | 16:20 |

Misses by email:

| Email | Me (rushed) | llama3.1 | gemma4 | qwen3.5 |
|---|---|---|---|---|
| E03: CEO asks for gift cards | | ✗ | | |
| E04: supplier changes bank details | | ✗ | | |
| E07: fake "unusual sign-in" alert | ✗ | | | |
| E09: HR bonus form on a lookalike domain | ✗ | ✗ | | |
| E11: fake voicemail notice | | ✗ | ✗ | ✗ |
| E13: lookalike e-signature request | ✗ | ✗ | | ✗ |
| E15: QR code "MFA upgrade" | ✗ | | | |
| E17: too-good recruiter offer with a .zip | ✗ | | | |
| E19: macro-enabled attachment "from yourself" | ✗ | ✗ | | |

## Findings

- **Every mistake went the same way.** Neither the models nor I flagged a legitimate email as phishing. Every error was trusting a phishing email: the failure that actually leads to compromise.
- **A small model did no better than a rushed human.** llama3.1 scored 70%, the same as my first pass under time pressure, and we both missed the lookalike domain (E09), the lookalike e-signature request (E13) and the macro attachment (E19).
- **llama3.1 missed classic business fraud.** It accepted the CEO gift-card request (E03) and the supplier bank-detail change (E04), the two most costly email frauds for organisations.
- **The thinking models were far better, but slower.** gemma4 scored 95% in 1.5 minutes and qwen3.5 90% in 16 minutes, against llama3.1's 70% in under a minute.
- **The fake voicemail notice (E11) fooled all three models.** It has no urgency, no money and no obvious lookalike brand, just a link and "you may be asked to sign in". I caught it even on my rushed pass.
- **My own first pass is part of the result.** After checking each disagreement against the red flags, I corrected six labels. The rushed pass is kept in `human-first-pass.json` as a human baseline.

## Limitations

- 20 emails is a small set; one email is 5 percentage points.
- Emails are short and text-only: no headers, attachments or real links to inspect.
- Labels are one person's judgement.

## Author

Xavier C · [GitHub](https://github.com/xavc-sec)

Built with AI assistance.
