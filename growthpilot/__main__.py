"""CLI: python -m growthpilot research filelens"""

from __future__ import annotations

import argparse

from growthpilot.agents import research

AGENTS = {"research": research.run}


def main() -> None:
    parser = argparse.ArgumentParser(prog="growthpilot")
    parser.add_argument("agent", choices=sorted(AGENTS))
    parser.add_argument("product", help="product id, e.g. filelens (see products/)")
    args = parser.parse_args()
    out = AGENTS[args.agent](args.product)
    print(f"Report written to {out}")


if __name__ == "__main__":
    main()
