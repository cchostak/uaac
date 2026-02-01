"""Profile loading helpers."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Optional

import yaml


@dataclass(frozen=True)
class Profile:
    name: str
    data: Dict[str, Any]
    source: str


def load_profile(path: Optional[str], default_filename: str, name: str) -> Profile:
    if path:
        payload = yaml.safe_load(Path(path).read_text())
        return Profile(name=name, data=payload, source=str(path))

    default_path = Path(__file__).with_name(default_filename)
    payload = yaml.safe_load(default_path.read_text())
    return Profile(name=name, data=payload, source=f"default:{default_filename}")
