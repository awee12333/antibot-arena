"""Mock data service — loads sample_data.json and serves it deterministically."""

from __future__ import annotations
import json
import os
from functools import lru_cache
from typing import Any

_DATA_PATH = os.path.join(
    os.path.dirname(__file__), "..", "..", "data", "sample_data.json"
)


@lru_cache(maxsize=1)
def _load() -> dict[str, Any]:
    path = os.path.abspath(_DATA_PATH)
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def get_sample() -> dict[str, Any]:
    """Return the full sample dataset."""
    return _load()


def get_wallets() -> list[dict[str, Any]]:
    return _load()["wallets"]


def get_sessions() -> list[dict[str, Any]]:
    return _load()["sessions"]


def get_economy() -> dict[str, Any]:
    return _load()["economy"]


def get_wallet_ids() -> list[str]:
    return [w["wallet_id"] for w in get_wallets()]


def get_wallets_by_ids(wallet_ids: list[str]) -> list[dict[str, Any]]:
    all_wallets = get_wallets()
    if not wallet_ids:
        return all_wallets
    return [w for w in all_wallets if w["wallet_id"] in wallet_ids]
