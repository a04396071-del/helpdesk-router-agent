"""CLI entry point for helpdesk routing."""

from __future__ import annotations

import argparse
import asyncio
import os
import sys

from .agents import handle_question


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Helpdesk Router Agent CLI")
    parser.add_argument("question", help="User question to route")
    return parser.parse_args()


async def _run(question: str) -> int:
    if not os.getenv("OPENAI_API_KEY"):
        print(
            "Warning: OPENAI_API_KEY is not set; using local fallback routing.",
            file=sys.stderr,
        )

    answer = await handle_question(question)
    print(answer)
    return 0


def main() -> int:
    args = parse_args()
    return asyncio.run(_run(args.question))


if __name__ == "__main__":
    raise SystemExit(main())
