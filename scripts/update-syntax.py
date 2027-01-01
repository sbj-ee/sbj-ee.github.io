#!/usr/bin/env python3
"""Regenerate light and dark syntax highlighting styles."""

import os
import subprocess
from pathlib import Path

root = Path(__file__).resolve().parent.parent
hugo = os.environ.get("HUGO", "hugo")


def styles(name, mode):
    return subprocess.check_output(
        [hugo, "gen", "chromastyles", "--style", name, "--mode", mode],
        cwd=root,
        text=True,
    )


css = (
    styles("github", "light")
    + "\n@media (prefers-color-scheme: dark) {\n"
    + styles("github-dark", "dark")
    + "\n}\n"
)
(root / "static/css/syntax.css").write_text(css, encoding="utf-8")
