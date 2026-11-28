"""Read-only wallet address utilities (no key handling)."""
from __future__ import annotations

import argparse
import csv
import re
from dataclasses import asdict, dataclass
from pathlib import Path

ADDRESS_RE = re.compile(r"^0x[0-9a-fA-F]{40}$")


def is_valid_address(value: str) -> bool:
    return bool(ADDRESS_RE.fullmatch(value.strip()))


@dataclass
class AddressEntry:
    address: str
    label: str = ""
    chain: str = ""


class AddressBook:
    def __init__(self):
        self.entries: list[AddressEntry] = []

    def add(self, entry: AddressEntry) -> bool:
        if not is_valid_address(entry.address):
            return False
        self.entries.append(entry)
        return True

    def export_csv(self, out: str = "reports/addresses.csv") -> str:
        p = Path(out)
        p.parent.mkdir(parents=True, exist_ok=True)
        with p.open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["address", "label", "chain"])
            w.writeheader()
            w.writerows(asdict(e) for e in self.entries)
        return str(p)


def main() -> None:
    parser = argparse.ArgumentParser(description="Read-only wallet address utilities")
    parser.add_argument("--validate", help="check a single EVM address")
    args = parser.parse_args()
    if args.validate:
        print("valid" if is_valid_address(args.validate) else "invalid")
    else:
        print("No action. Try --validate 0x...")


if __name__ == "__main__":
    main()
