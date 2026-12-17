# 9-Chain USDT / USDC Freeze & Address-Poisoning Preflight Guard

[![Try 3 Free Live Checks](https://img.shields.io/badge/Live_Demo-3_Free_Checks_(No_Login)-8b5cf6?style=for-the-badge)](https://skdatalabs.com/usdt-firewall)
[![Whop](https://img.shields.io/badge/Whop-$29--$79%2Fmo-ff6243?style=for-the-badge)](https://skdatalabs.com/usdt-firewall)
[![Apify MCP](https://img.shields.io/badge/MCP_Server-Apify-00b8d9?style=for-the-badge)](https://apify.com/skdatalabs/skverity-payment-firewall-kyb-b2b-mcp)

One poisoned lookalike wallet or frozen Tether address means permanent loss. Run a **1-second preflight check** across **9 blockchains** before signing any USDT or USDC payout.

> **Zero-login live test (3 free checks, no card, no wallet):** [skdatalabs.com/usdt-firewall](https://skdatalabs.com/usdt-firewall)

## Supported Chains (Live Contract RPC)

`TRON TRC-20` · `Ethereum` · `Base` · `Arbitrum` · `Optimism` · `Polygon` · `BSC` · `Avalanche` · `Solana`

## What It Checks

- **On-Chain Freeze / Blacklist State:** live RPC calls against official Tether USDT & Circle USDC contracts.
- **US Treasury OFAC SDN Sanctions Screening:** checks destination wallets against OFAC sanctions lists.
- **Vanity Address-Poisoning Guard:** compares intended vs. pasted address to catch prefix/suffix lookalike spoofing.
- **1-Click Explorer Proof Links:** direct links to Tronscan, Etherscan, BaseScan, Arbiscan, BscScan, or Solscan.

## Quick Start (Zero Dependencies — Python 3.9+)

```bash
git clone https://github.com/Stayfinmatch/9-chain-usdt-preflight-guard.git
cd 9-chain-usdt-preflight-guard

# Free guest preview (no API key needed)
python3 preflight.py --wallet TQn9Y2khEsLJW1ChVWFMSMeRDow5KcbLSE --token USDT

# Paid mode (1,500-7,500 checks/mo via Whop key)
export SKDATALABS_API_KEY="YOUR_WHOP_KEY"
python3 preflight.py --wallet TQn9Y2khEsLJW1ChVWFMSMeRDow5KcbLSE --token USDT --amount 10000
```

## Pricing

- **Free Guest Preview:** 3 live checks / hr — [skdatalabs.com/usdt-firewall](https://skdatalabs.com/usdt-firewall)
- **Starter ($29/mo):** 1,500 live checks/mo + CSV/JSON audit receipts + REST/MCP API
- **Pro Treasury ($79/mo):** 7,500 live checks/mo + 250 watched treasury addresses
- **x402 (AI Agents):** Pay-per-call on Base / BSC / Solana via `https://api.skdatalabs.com`
