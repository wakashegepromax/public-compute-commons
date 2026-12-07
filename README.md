# Public Compute Commons

A toolkit small nonprofits, community clinics, and community groups can run and govern themselves — instead of renting AI from a distant cloud.

**Status: v0.1, concept stage, no users yet.** Contributions welcome. This is honest about that: no users, downloads, or impact claimed.

## Problem

Small organisations can't afford cloud AI, can't govern it, and can't keep sensitive data local. They need a simple way to answer: what can we run here, does it work well enough, and what does it cost?

## What this does

- `pcc check` — what hardware / RAM / disk is here, and what small model fits
- `pcc eval` — run a tiny local eval: 10 prompts, record pass/fail + latency
- `pcc cost` — local vs cloud cost for those 10 prompts

## Quickstart

```bash
pip install -e .
pcc check
pcc eval
pcc cost
```

Requires Python 3.10+ and no paid API key. The eval in v0.1 uses a local stub responder so you can run it offline; plug in your own local model by passing a responder function to `run_eval()` in `src/pcc/eval.py`.

## Who it's for first

- Small US nonprofits and community clinics
- Community groups in Nigeria and West Africa

## Examples

- `examples/clinic-intake.md` — a community clinic triaging intake notes locally
- `examples/nonprofit-faq.md` — a small nonprofit answering FAQs offline

## License

MIT — see `LICENSE`.
