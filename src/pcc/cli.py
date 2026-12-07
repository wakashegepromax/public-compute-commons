"""CLI: `pcc check`, `pcc eval`, `pcc cost`."""
import argparse
import json

from .check import check
from .cost import estimate_cost
from .eval import run_eval


def main(argv=None):
    parser = argparse.ArgumentParser(prog="pcc", description="Public Compute Commons")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("check", help="Check what this machine can run locally")
    sub.add_parser("eval", help="Run a tiny 10-prompt local eval")
    sub.add_parser("cost", help="Estimate local vs cloud cost for 10 prompts")
    args = parser.parse_args(argv)
    if args.command == "check":
        print(json.dumps(check(), indent=2))
    elif args.command == "eval":
        result = run_eval()
        print(f"{result['passed']}/{result['total']} passed, "
              f"avg latency {result['avg_latency_s']}s")
        print(json.dumps(result, indent=2))
    elif args.command == "cost":
        print(json.dumps(estimate_cost(), indent=2))
