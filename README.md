# wallet-toolkit

**Read-only wallet address analytics and batch utilities.**

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg) ![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg) ![Status](https://img.shields.io/badge/Status-active-green.svg)

> ⚠️ **Safety first / 安全声明**
> Testnet, owned funds or explicitly authorized environments only. Never commit private keys, mnemonics or API keys.
> 仅限测试网、自有资金或获授权环境。绝不提交私钥、助记词或 API Key。不用于攻击、盗取或规避监管。


## Overview
Utilities for working with **public addresses**: format validation, address books, batch exports. The toolkit never imports, reads or stores a private key or mnemonic.

## Features
- EVM address format validation (checksum-free structural check).
- Address book with labels and chain tags.
- CSV export for personal records.
- Batch input from a newline-separated file.
- No network calls, no signing, no custody.

## Quick start
```bash
git clone https://github.com/zhunai347890/wallet-toolkit.git
cd wallet-toolkit
python src/wallet_toolkit.py --validate 0x0000000000000000000000000000000000000000
```

## Configuration
No credentials required. Optional `OUTPUT_DIR` for exported reports.

## Safety
If a tool ever asks for a seed phrase, it is not this one. Never paste secrets into an issue or a config file committed to git.


## Roadmap
- [ ] Core framework and documentation
- [ ] Community feedback and issue-driven improvements
- [ ] Optional provider adapters (testnet first)

## Contributing
Issues and pull requests are welcome. Keep changes small, documented and testnet-safe.
Read [SECURITY.md](SECURITY.md) before opening a PR.

## License
[MIT](LICENSE) © 2026 Zhunai · Onchain Labs
