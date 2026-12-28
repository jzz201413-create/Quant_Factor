import argparse
import json
from pathlib import Path
from .config import load_config
from .catalog import build_catalog
from .pipeline import run


def main():
    parser = argparse.ArgumentParser(prog="quant-factor")
    commands = parser.add_subparsers(dest="command", required=True)
    mining = commands.add_parser("mine", help="Run a leakage-aware factor study")
    mining.add_argument("--config", type=Path, required=True)
    mining.add_argument("--output", type=Path, required=True)
    catalog = commands.add_parser("catalog", help="List Qlib and generated factor candidates")
    catalog.add_argument("--no-alpha158", action="store_true")
    args = parser.parse_args()
    if args.command == "mine":
        result = run(load_config(args.config), args.output)
        print(json.dumps({"run_id": result["run_id"], "candidates": result["candidate_count"],
                          "selected": result["selected_count"], "output": str(args.output)}, indent=2))
    else:
        print(json.dumps([f.__dict__ for f in build_catalog(not args.no_alpha158)], indent=2))


if __name__ == "__main__":
    main()
