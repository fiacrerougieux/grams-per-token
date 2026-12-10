#!/usr/bin/env python3
"""Optional: add a short per-provider reading of a disclosure-watch report (needs ANTHROPIC_API_KEY).

Suggestions only. The note is appended under a clearly labelled heading; it never changes a
grade or any data file. The GitHub Action runs this step only when the secret is configured.

Usage:
    python3 scripts/watch_summarise.py report.md   # appends the note to report.md in place
"""
from __future__ import annotations

import sys
from pathlib import Path

import anthropic

SYSTEM = (
    "You review a monthly change report for a public scorecard of AI providers' energy and emissions "
    "disclosure. Criteria: location, pue, hardware, model_size, per_request_energy, accounting, "
    "water_embodied, training, each graded 0-3. For each provider with changed sentences, say in one or two "
    "sentences whether the change could affect a criterion and which, quoting the new wording. "
    "Say plainly when a change looks irrelevant (navigation, marketing, dates). Do not assign grades; "
    "a maintainer decides. Plain Markdown bullets, no preamble."
)


def main(path: str) -> int:
    report = Path(path).read_text()
    if "## Pages whose energy or emissions wording changed" not in report:
        return 0  # nothing for a model to read
    client = anthropic.Anthropic()
    response = client.beta.messages.create(
        model="claude-opus-5-5",
        max_tokens=4000,
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        output_config={"effort": "low"},
        system=SYSTEM,
        messages=[{"role": "user", "content": report}],
    )
    if response.stop_reason == "refusal":
        note = "_The model declined to summarise this report._"
    else:
        note = "\n".join(b.text for b in response.content if b.type == "text").strip()
    with open(path, "a") as fh:
        fh.write("\n## Model reading (suggestions only, not a re-grade)\n\n" + note + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1]))
