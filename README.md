# 🛡️ Wallet Watchtower

A tiny multi-chain EVM wallet monitor for builders, airdrop farmers, and treasury operators.

![Python](https://img.shields.io/badge/python-3.9+-blue) ![Chains](https://img.shields.io/badge/chains-ETH%20%7C%20Base%20%7C%20Arbitrum%20%7C%20Polygon-purple)

## Features
- Monitor many wallets from CLI
- Supports Ethereum, Base, Arbitrum, Polygon
- Shows native balances + nonce
- Simple risk flags: dust wallet, unused wallet, high-value wallet
- JSON mode for automation
- Watch mode for live monitoring
- No paid API key required

## Quick start
```bash
python3 wallet_watchtower.py 0xYourWallet --chain base
```

## Usage
```bash
python wallet_watchtower.py 0x0000000000000000000000000000000000000000 --chain eth
python wallet_watchtower.py --file wallets.txt --chain base
python wallet_watchtower.py --file wallets.txt --chain arb --watch 60
python wallet_watchtower.py --file wallets.txt --chain polygon --json
```

## wallets.txt
```text
0x1111111111111111111111111111111111111111 main
0x2222222222222222222222222222222222222222 burner
```

## Project structure
```text
wallet-watchtower/
├── wallet_watchtower.py
├── wallets.example.txt
├── README.md
└── LICENSE
```

## Why it is useful
Before doing mints, swaps, or quests, you need fast visibility: which wallets have gas, which are unused, and which should be handled carefully.

## License
MIT
