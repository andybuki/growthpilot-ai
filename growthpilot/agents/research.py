"""Research agent: competitors, keywords, directories, communities, fresh threads."""

from __future__ import annotations

import datetime as dt
from pathlib import Path

import yaml

from growthpilot import llm

ROOT = Path(__file__).resolve().parents[2]


def run(product_id: str) -> Path:
    profile_path = ROOT / "products" / f"{product_id}.yaml"
    profile = profile_path.read_text(encoding="utf-8")
    name = yaml.safe_load(profile).get("name", product_id)

    system = (ROOT / "prompts" / "research.md").read_text(encoding="utf-8")
    today = dt.date.today().isoformat()
    prompt = f"Today is {today}.\n\nProduct profile (YAML):\n\n{profile}"

    text, usage = llm.run(system, prompt, web=True)

    out_dir = ROOT / "reports" / product_id
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / f"{today}-research.md"
    out.write_text(
        f"# Исследование: {name} — {today}\n\n{text}\n\n---\n"
        f"_Токены: вход {usage['input_tokens']}, выход {usage['output_tokens']}_\n",
        encoding="utf-8",
    )
    return out
