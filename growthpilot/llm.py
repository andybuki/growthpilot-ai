"""Thin wrapper around the Claude API used by all agents."""

from __future__ import annotations

import os

import anthropic

MODEL = os.environ.get("GROWTHPILOT_MODEL", "claude-opus-5-5")

WEB_SEARCH = {"type": "web_search_20260209", "name": "web_search", "max_uses": 25}


class RefusalError(RuntimeError):
    pass


def run(system: str, prompt: str, *, web: bool = False, effort: str = "high",
        max_tokens: int = 64000, max_continuations: int = 5) -> tuple[str, dict]:
    """Run one agent task and return (text, usage).

    Streams the response, resumes server-tool turns that pause, and lets the API
    fall back to another model if the request is declined by a safety classifier.
    """
    client = anthropic.Anthropic()
    messages: list[dict] = [{"role": "user", "content": prompt}]
    tools = [WEB_SEARCH] if web else []
    usage = {"input_tokens": 0, "output_tokens": 0}

    for _ in range(max_continuations + 1):
        with client.beta.messages.stream(
            model=MODEL,
            max_tokens=max_tokens,
            system=system,
            messages=messages,
            tools=tools,
            output_config={"effort": effort},
            betas=["server-side-fallback-2026-07-01"],
            fallbacks="default",
        ) as stream:
            response = stream.get_final_message()

        usage["input_tokens"] += response.usage.input_tokens
        usage["output_tokens"] += response.usage.output_tokens

        if response.stop_reason == "refusal":
            raise RefusalError(str(response.stop_details))
        if response.stop_reason == "pause_turn":
            messages.append({"role": "assistant", "content": response.content})
            continue
        break

    text = "\n".join(b.text for b in response.content if b.type == "text").strip()
    if response.stop_reason == "max_tokens":
        text += "\n\n_(отчёт обрезан: достигнут лимит max_tokens)_"
    return text, usage
