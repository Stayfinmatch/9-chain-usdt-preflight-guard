#!/usr/bin/env python3
"""Zero-dependency CLI for 9-Chain USDT/USDC Freeze, OFAC & Address-Poisoning Preflight."""
import argparse
import json
import os
import urllib.error
import urllib.request

DEFAULT_BASE = os.environ.get("SKDATALABS_API_BASE", "https://api.skdatalabs.com").rstrip("/")


def call_api(url: str, payload: dict, api_key: str = "") -> dict:
    headers = {"Content-Type": "application/json", "Accept": "application/json", "User-Agent": "SKDL-USDT-CLI/1.0"}
    if api_key:
        headers["X-API-Key"] = api_key
    req = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"), headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8", errors="replace"))
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8", errors="replace")
        raise SystemExit(f"HTTP {e.code}: {raw[:400]}")


def main() -> None:
    ap = argparse.ArgumentParser(description="Check USDT/USDC freeze status, OFAC & address poisoning across 9 chains.")
    ap.add_argument("--wallet", required=True, help="Recipient wallet address (TRON T..., EVM 0x..., or Solana)")
    ap.add_argument("--token", default="USDT", choices=["USDT", "USDC"], help="Stablecoin symbol")
    ap.add_argument("--chain", default="auto", help="Chain override or 'auto'")
    ap.add_argument("--expected-wallet", default="", help="Optional baseline wallet for address-poisoning comparison")
    ap.add_argument("--amount", type=float, default=10000, help="Transfer amount in USD")
    ap.add_argument("--api-key", default=os.environ.get("SKDATALABS_API_KEY", ""), help="Optional Whop API key")
    args = ap.parse_args()

    if args.api_key:
        url = f"{DEFAULT_BASE}/v1/kyb/wire-preflight"
        payload = {
            "wallet_address": args.wallet,
            "token_symbol": args.token,
            "chain": args.chain,
            "amount_usd": args.amount,
            "expected_prior_wallet": args.expected_wallet or None,
        }
    else:
        url = f"{DEFAULT_BASE}/v1/public/terminal-demo"
        payload = {
            "action": "usdt_wire_preflight",
            "params": {
                "wallet_address": args.wallet,
                "token_symbol": args.token,
                "chain": args.chain,
                "amount_usd": args.amount,
                "expected_prior_wallet": args.expected_wallet,
            },
        }
    result = call_api(url, payload, api_key=args.api_key)
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
