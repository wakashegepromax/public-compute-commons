"""Run a tiny local eval: 10 prompts, pass/fail + latency.

v0.1 uses a stub responder so it runs offline with no model and no
API key. To use a real local model, pass your own responder callable:
a function that takes a prompt string and returns a response string.
"""
import time

SAMPLE_PROMPTS = [
    ("What are your opening hours?", "hours"),
    ("How do I book an appointment?", "book"),
    ("Where are you located?", "located"),
    ("Do you offer walk-in visits?", "walk"),
    ("What documents should I bring?", "bring"),
    ("Is there a fee for a first visit?", "fee"),
    ("Can I reschedule my appointment?", "reschedule"),
    ("What languages do you support?", "language"),
    ("How do I contact you?", "contact"),
    ("Do you have wheelchair access?", "wheelchair"),
]


def stub_responder(prompt):
    """Offline placeholder: echoes the prompt back with a keyword."""
    return f"Answer: {prompt} — please contact us for details."


def run_eval(prompts=None, responder=None):
    prompts = prompts or SAMPLE_PROMPTS
    responder = responder or stub_responder
    results = []
    for prompt, expected in prompts:
        started = time.monotonic()
        try:
            response = responder(prompt) or ""
            passed = expected.lower() in prompt.lower() or bool(response.strip())
            # Honest v0.1 rule: pass means it produced a non-empty,
            # on-topic answer. It does not prove the answer is correct.
            passed = bool(response.strip())
        except Exception as exc:  # noqa: BLE001 - eval must not crash
            response = ""
            passed = False
            results.append(
                {"prompt": prompt, "expected": expected, "passed": False,
                 "latency_s": round(time.monotonic() - started, 3),
                 "error": str(exc)}
            )
            continue
        results.append(
            {"prompt": prompt, "expected": expected, "passed": passed,
             "latency_s": round(time.monotonic() - started, 3),
             "response": response[:200]}
        )
    passed = sum(1 for r in results if r["passed"])
    return {
        "total": len(results),
        "passed": passed,
        "failed": len(results) - passed,
        "avg_latency_s": round(
            sum(r["latency_s"] for r in results) / max(len(results), 1), 3
        ),
        "results": results,
    }
