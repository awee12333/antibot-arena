"""Click CLI for AntiBot Arena."""

from __future__ import annotations
import asyncio
import json

import click

from backend.services.pipeline import run_pipeline
from backend.services.mock_data import get_wallet_ids


@click.group()
def cli() -> None:
    """AntiBot Arena CLI."""


@cli.command()
@click.option("--wallet", "wallet_ids", multiple=True, help="Wallet ID(s) to analyze")
def scan(wallet_ids: tuple[str, ...]) -> None:
    """Run a scan for one or more wallets."""
    selected = list(wallet_ids) if wallet_ids else get_wallet_ids()[:3]
    result = asyncio.run(run_pipeline(wallet_ids=selected, session_id="cli-scan"))
    click.echo(json.dumps(result, indent=2))


@cli.command()
@click.option("--wallet", "wallet_ids", multiple=True, help="Wallet ID(s) to include")
def report(wallet_ids: tuple[str, ...]) -> None:
    """Print a short human-readable report."""
    selected = list(wallet_ids) if wallet_ids else get_wallet_ids()
    result = asyncio.run(run_pipeline(wallet_ids=selected, session_id="cli-report"))
    enforcement = result["enforcement"]
    abuse = result["abuse_score"]
    click.echo("AntiBot Arena Report")
    click.echo(f"Recommendation: {enforcement['recommendation']}")
    click.echo(f"Risk level: {abuse['risk_level']}")
    click.echo(f"Abuse score: {abuse['abuse_score']}")
    click.echo(f"Affected wallets: {', '.join(enforcement['affected_wallets'])}")


@cli.command()
def demo() -> None:
    """Run the deterministic sample demo."""
    result = asyncio.run(run_pipeline(session_id="cli-demo"))
    click.echo("Demo complete")
    click.echo(json.dumps({
        "scenario": result["scenario"],
        "tokens": result["total_tokens_used"],
        "recommendation": result["enforcement"]["recommendation"],
    }, indent=2))


if __name__ == "__main__":
    cli()
