# wallet-toolkit

**Read-only wallet address analytics and batch utilities.**

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg) ![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg) ![Tests](https://github.com/zhunai347890/wallet-toolkit/actions/workflows/ci.yml/badge.svg)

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
# valid

# Validate a batch of newline-separated addresses
python src/wallet_toolkit.py --validate-file addresses.txt
```

Batch output includes line numbers for invalid entries:

```json
{
  "total_lines": 5,
  "valid": [1, 5],
  "invalid": [3],
  "valid_count": 2,
  "invalid_count": 1
}
```

Blank lines and `#` comments are ignored. Files with a UTF-8 BOM (common in spreadsheet exports) are accepted; the BOM is stripped before validation.

**Exit codes:** `0` = validation completed, `2` = input file unreadable / not UTF-8 / no action selected. Errors are printed to stderr without echoing the supplied path.

### Address book and CSV export (Python API)

```python
from src.wallet_toolkit import AddressBook, AddressEntry

book = AddressBook()
book.add(AddressEntry("0x0000000000000000000000000000000000000000", "example", "11155111"))
book.export_csv("reports/addresses.csv")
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

## Support
If this tool is useful, voluntary onchain contributions are welcome. Addresses for BTC / TRON / EVM / Solana and network notes: [web3-toolkit/docs/SUPPORT.md](https://github.com/zhunai347890/web3-toolkit/blob/main/docs/SUPPORT.md). Plain transfer only — no signing, no approval.

## License
[MIT](LICENSE) © 2026 Zhunai · Onchain Labs
