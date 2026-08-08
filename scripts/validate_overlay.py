from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BLOCKED_SUFFIXES = {".pdf", ".xlsx", ".xls", ".sav", ".parquet", ".pt", ".pth", ".ckpt"}
SECRET_PATTERNS = [
    re.compile("github" + r"_pat_[A-Za-z0-9_]+"),
    re.compile("gh" + r"p_[A-Za-z0-9]+"),
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
]

failures: list[str] = []
for path in ROOT.rglob("*"):
    if not path.is_file() or ".git" in path.parts:
        continue
    rel = path.relative_to(ROOT)
    if path.suffix.lower() in BLOCKED_SUFFIXES:
        failures.append(f"Blocked binary/research artifact in overlay: {rel}")
    if path.suffix.lower() in {".py", ".md", ".toml", ".yaml", ".yml", ".txt", ".cff", ".bib"}:
        text = path.read_text(encoding="utf-8", errors="ignore")
        for pattern in SECRET_PATTERNS:
            if pattern.search(text):
                failures.append(f"Possible secret in {rel}: {pattern.pattern}")

if failures:
    raise SystemExit("\n".join(failures))
print("Overlay validation passed.")
