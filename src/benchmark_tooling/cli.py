import argparse

from . import __version__


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="benchmark-tooling",
        description="Benchmark Tooling CLI for AI agent evaluation.",
    )
    parser.add_argument("--version", action="version", version=__version__)

    subparsers = parser.add_subparsers(dest="command")

    run_parser = subparsers.add_parser("run", help="Run a benchmark")
    run_parser.add_argument("config", help="Path to a benchmark config file")

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "run":
        print(f"Running benchmark config: {args.config}")
    else:
        parser.print_help()
