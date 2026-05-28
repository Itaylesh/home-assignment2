#!/usr/bin/env python3
"""
Assignment 02 — AI Agent Translation Chain (Level 4)
=====================================================

Usage
-----
  python main.py "One for all and all for one"
  python main.py "One for all and all for one" --demo
  python main.py "One for all and all for one" --output result.json
  python main.py --list-agents
  python main.py --help

Modes
-----
  live (default)  — Uses Google Translate (free endpoint, no API key needed).
                    Requires internet access.
  demo (--demo)   — Fully offline, uses hardcoded translations and approximate
                    similarity scores.  Use when internet is unavailable.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

# ---------------------------------------------------------------------------
# Load .env if present (optional configuration)
# ---------------------------------------------------------------------------
try:
    from dotenv import load_dotenv  # type: ignore[import]
    load_dotenv()
except ImportError:
    pass


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="main.py",
        description="AI Agent Translation Chain — English→French→Hebrew→English + Semantic Comparison",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py "One for all and all for one"
  python main.py "The early bird catches the worm" --demo
  python main.py "To be or not to be, that is the question" --output result.json
  python main.py --list-agents
        """,
    )
    parser.add_argument(
        "sentence",
        nargs="?",
        help="English sentence to run through the translation chain.",
    )
    parser.add_argument(
        "--demo",
        action="store_true",
        default=False,
        help="Offline demo mode — uses hardcoded translations and approximate similarity.",
    )
    parser.add_argument(
        "--output",
        metavar="FILE",
        default=None,
        help="Save the result as a JSON file (e.g. result.json).",
    )
    parser.add_argument(
        "--list-agents",
        action="store_true",
        default=False,
        help="Print all registered agents and their active Skills, then exit.",
    )
    parser.add_argument(
        "--no-color",
        action="store_true",
        default=False,
        help="Disable rich terminal colors (plain text output).",
    )
    return parser


# ---------------------------------------------------------------------------
# Rich output helpers
# ---------------------------------------------------------------------------

def _print_banner(console) -> None:
    from rich.rule import Rule
    console.print()
    console.print(Rule("[bold cyan]Assignment 02 — AI Agent Translation Chain[/bold cyan]"))
    console.print("[dim]Lecture 05 · AI Agents: Vectors, Tokens, Skills, and Agent Chains[/dim]")
    console.print()


def _print_agents_table(orchestrator, console) -> None:
    from rich.table import Table

    table = Table(title="Registered Agents & Active Skills", show_lines=True)
    table.add_column("Agent", style="cyan")
    table.add_column("Active Skill", style="green")
    table.add_column("Role", style="white")

    roles = [
        "Step 1 — English → French",
        "Step 2 — French → Hebrew",
        "Step 3 — Hebrew → English",
        "Step 4 — Semantic comparison",
    ]
    for i, entry in enumerate(orchestrator.agents_summary()):
        table.add_row(entry["agent"], entry["skill"], roles[i])

    console.print(table)
    console.print()


def _print_chain_result(result, console) -> None:
    from rich.panel import Panel
    from rich.table import Table
    from rich import box

    # Chain steps table
    steps_table = Table(title="Translation Chain Steps", show_lines=True, box=box.ROUNDED)
    steps_table.add_column("Step", style="bold", width=6)
    steps_table.add_column("Stage", style="cyan", width=26)
    steps_table.add_column("Active Skill", style="green", width=28)
    steps_table.add_column("Output", style="white")

    step_outputs = [
        (1, "English → French",   result.steps[0]["skill"] if result.steps else "", result.french),
        (2, "French → Hebrew",    result.steps[1]["skill"] if len(result.steps) > 1 else "", result.hebrew),
        (3, "Hebrew → English",   result.steps[2]["skill"] if len(result.steps) > 2 else "", result.back_english),
    ]
    for step_num, stage, skill, output in step_outputs:
        steps_table.add_row(str(step_num), stage, skill, output)

    console.print(steps_table)
    console.print()

    # Similarity result panel
    sim_pct = result.similarity * 100
    dist_pct = result.distance * 100

    if result.similarity >= 0.90:
        sim_color = "green"
        bar_filled = int(result.similarity * 20)
    elif result.similarity >= 0.70:
        sim_color = "yellow"
        bar_filled = int(result.similarity * 20)
    else:
        sim_color = "red"
        bar_filled = int(result.similarity * 20)

    bar = "█" * bar_filled + "░" * (20 - bar_filled)

    sim_content = (
        f"\n"
        f"  [bold]Original English:[/bold]   {result.original_english}\n"
        f"  [bold]Back-translated:  [/bold]   {result.back_english}\n"
        f"\n"
        f"  [{sim_color}][bold]Similarity:[/bold]  {result.similarity:.4f}  ({sim_pct:.1f}%)[/{sim_color}]\n"
        f"  [bold]Distance:[/bold]    {result.distance:.4f}  ({dist_pct:.1f}%)\n"
        f"\n"
        f"  [{sim_color}]{bar}[/{sim_color}]\n"
        f"\n"
        f"  [bold]Interpretation:[/bold] [{sim_color}]{result.interpretation}[/{sim_color}]\n"
    )

    console.print(
        Panel(
            sim_content,
            title="[bold]Semantic Comparison (Vector Distance)[/bold]",
            border_style=sim_color,
        )
    )

    # Final summary
    mode_tag = "[yellow][DEMO][/yellow]" if result.demo_mode else "[green][LIVE][/green]"
    console.print(
        f"  Mode: {mode_tag}  "
        f"  Elapsed: [dim]{result.elapsed_seconds:.2f}s[/dim]"
    )
    console.print()


def _print_plain(result) -> None:
    """Plain text output (--no-color mode)."""
    print("=" * 60)
    print("Assignment 02 — AI Agent Translation Chain")
    print("=" * 60)
    print(f"\nOriginal English : {result.original_english}")
    print(f"French           : {result.french}")
    print(f"Hebrew           : {result.hebrew}")
    print(f"Back to English  : {result.back_english}")
    print(f"\nSimilarity score : {result.similarity:.4f}")
    print(f"Distance score   : {result.distance:.4f}")
    print(f"Interpretation   : {result.interpretation}")
    print(f"\nMode             : {'DEMO' if result.demo_mode else 'LIVE'}")
    print(f"Elapsed          : {result.elapsed_seconds:.2f}s")
    print("=" * 60)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> int:
    parser = _build_parser()
    args = parser.parse_args()

    # Lazy import to keep startup fast
    from src.orchestrator import TranslationOrchestrator

    orchestrator = TranslationOrchestrator(demo=args.demo)

    # --list-agents
    if args.list_agents:
        if args.no_color:
            for entry in orchestrator.agents_summary():
                print(f"  {entry['agent']}  →  skill: {entry['skill']}")
        else:
            try:
                from rich.console import Console
                console = Console()
                _print_banner(console)
                _print_agents_table(orchestrator, console)
            except ImportError:
                for entry in orchestrator.agents_summary():
                    print(f"  {entry['agent']}  →  skill: {entry['skill']}")
        return 0

    # Require a sentence
    if not args.sentence:
        parser.print_help()
        return 1

    sentence = args.sentence.strip()
    if not sentence:
        print("Error: sentence must not be empty.", file=sys.stderr)
        return 1

    # Run the orchestrator
    try:
        result = orchestrator.run(sentence)
    except RuntimeError as exc:
        print(f"\nError: {exc}", file=sys.stderr)
        return 1

    # Display
    if args.no_color:
        _print_plain(result)
    else:
        try:
            from rich.console import Console
            console = Console()
            _print_banner(console)
            _print_chain_result(result, console)
        except ImportError:
            _print_plain(result)

    # Save JSON if requested
    if args.output:
        output_path = Path(args.output)
        orchestrator.save_json(result, output_path)
        if not args.no_color:
            try:
                from rich.console import Console
                Console().print(f"  [dim]Result saved to[/dim] [cyan]{output_path}[/cyan]\n")
            except ImportError:
                print(f"Result saved to {output_path}")
        else:
            print(f"Result saved to {output_path}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
