"""A quiet action is kept only when the score is correct."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['quietmode']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import quietmode

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, action, kind):
    label = quietmode.score(action, kind)
    if label != "correct":
        return _refuse(label)
    return _keep(directory, label)
