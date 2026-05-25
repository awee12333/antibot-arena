"""Data service — thin wrapper used by agents to fetch input data."""

from __future__ import annotations
from typing import Any
from backend.services.mock_data import (
    get_wallets_by_ids,
    get_sessions,
    get_economy,
    get_sample,
)


def fetch_wallet_data(wallet_ids: list[str]) -> dict[str, Any]:
    wallets = get_wallets_by_ids(wallet_ids)
    sessions = [
        s for s in get_sessions()
        if not wallet_ids or s["wallet_id"] in wallet_ids
    ]
    economy = get_economy()
    sample = get_sample()
    return {
        "wallets": wallets,
        "sessions": sessions,
        "economy": economy,
        "scenario": sample.get("scenario"),
        "metadata": sample.get("metadata", {}),
    }
