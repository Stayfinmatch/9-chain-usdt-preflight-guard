# 9-Chain USDT / USDC Freeze & Address-Poisoning Preflight Guard

> **Tether WDK (`@tetherto/wdk`) Middleware:** Looking for our 100% local-first, zero-dependency `@tetherto/wdk` plugin (`wdk.registerMiddleware()` across EVM/ERC-4337, TRON, and Solana with zero external API calls)? See [**`tether-wdk-preflight-guard` on GitHub**](https://github.com/Stayfinmatch/tether-wdk-preflight-guard) and [**npm**](https://www.npmjs.com/package/tether-wdk-preflight-guard).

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
```

Free guest preview (no API key needed):

```bash
python3 preflight.py --wallet TQn9Y2khEsLJW1ChVWFMSMeRDow5KcbLSE --token USDT
```

Paid mode (1,500-7,500 checks/mo via Whop key):

```bash
export SKDATALABS_API_KEY="YOUR_WHOP_KEY"
python3 preflight.py --wallet TQn9Y2khEsLJW1ChVWFMSMeRDow5KcbLSE --token USDT --amount 10000
```

## Unified Pricing & Turnkey Dataset Packs (Single Source of Truth)

| Plan / Pack | Price | Included Monthly Quota & Deliverables | Instant Checkout (Card or Web3) |
| :--- | :---: | :--- | :--- |
| **Free Preview** | **$0** | **3 live masked B2B previews/mo** (no key needed) + **25 sandbox calls/mo** (`skv_live_...`) | [Get Free Sandbox Key](https://api.skdatalabs.com/clay) |
| **Starter API** | **$29/mo** | **500 full unmasked calls/mo** across all KYB, IBAN, 9-chain USDT Freeze & B2B endpoints + 25 D1 watched vendors | [Unlock Starter ($29)](https://whop.com/sk-data-labs/supplier-iban-invoice-firewall) |
| **Turnkey B2B CSV Pack** | **$49/mo**<br>*(or $79 1-time)* | **Full Unmasked CSV Exports** (*US FMCSA Freight Brokers* & *SEC Form D Funded Startups*) + **2,500 B2B batches/mo** + Clay Webhook | [Unlock CSV Vault ($49)](https://whop.com/checkout/plan_Ke9MbJdfGpeUo) · [1-Time Kit ($79)](https://whop.com/checkout/plan_xnkYt9ZgHUTUA) |
| **Growth All-in-One** | **$99/mo** | **2,500 full KYB + B2B API calls/mo** + **BOTH Weekly FMCSA & SEC Form D CSV Drops** + 200 D1 watched vendors | [Upgrade Growth ($99)](https://api.skdatalabs.com/packs#checkout) |
| **Scale / x402 Agents** | **$299/mo**<br>*(or $0.01–$0.22)* | **10,000 API calls/mo** + 2,000 D1 monitors, or headless pay-per-call **x402 USDC** on Base & Solana | [Scale & Web3 2-Sec Unlock](https://api.skdatalabs.com/packs#checkout) |

> **2-Second Non-Custodial Web3 Activation (Zero Signup):** Send `$29`, `$49`, `$99`, or `$299` USDC/USDT on **Base / Ethereum / BNB / Arbitrum** (`0xFDdE13D4E1503aB8b559681509F9Ab3Cf5F1cF6A`) or **TRON TRC-20** (`TZ2ueDzhLTuYEBceS9QpSYTXJicFMBWh4P`) and paste your `txHash` at **[api.skdatalabs.com/packs](https://api.skdatalabs.com/packs)** (or `POST /v1/billing/buy-pack-x402`).

<!-- SKDL_V72_SUPER_FUNNEL_CTA_START -->
## Pay with x402 v2 (`$0.05` Flat) or `$5` Agent Micro-Pack (`150` Calls)

- **Autonomous Agent Manifest:** [`https://api.skdatalabs.com/.well-known/agent-funnel.json`](https://api.skdatalabs.com/.well-known/agent-funnel.json)
- **Single-Call x402 v2 (`$0.05` flat, zero API key):** Base EIP-3009 USDC & Solana SPL USDC across all KYB & B2B routes (`?sample=1` for free preview).
- **`$5` Agent Micro-Pack (`150` unmasked calls · `$0.033/call`) & `$49` B2B CSV Packs:** Send `$5` or `$49` USDC/USDT on Base/ETH/BNB/Arbitrum (`0xFDdE13D4E1503aB8b559681509F9Ab3Cf5F1cF6A`), Solana (`4GhPjVaGdArELrHXrVRFNAHSJUiNc4ATM7bhb2gA1Z1p`), or TRON (`TZ2ueDzhLTuYEBceS9QpSYTXJicFMBWh4P`) -> `POST https://api.skdatalabs.com/v1/billing/buy-pack-x402` with `planId: "micro_150"` (or card checkout at [`api.skdatalabs.com/packs`](https://api.skdatalabs.com/packs)).
- **Focused MCP Endpoints:** KYB Firewall `https://api.skdatalabs.com/mcp/kyb` · B2B Datasets `https://api.skdatalabs.com/mcp/b2b` · SKArbitra Zero-Custody Quant Router (`$0` API fee, `0 bps` Polymarket surcharge) `https://trade.skdatalabs.com/mcp`.
<!-- SKDL_V72_SUPER_FUNNEL_CTA_END -->
