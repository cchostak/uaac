"""UI artifact generator."""

from __future__ import annotations

import json
from typing import Dict

from uaac.ir.schema import ApplicationIR
from uaac.profiles import Profile


def generate(ir: ApplicationIR, architecture: Profile) -> Dict[str, str]:
    ui_profile = architecture.data.get("architecture", {}).get("frontend", {})
    payload = {
        "ir_version": ir.version,
        "frontend": ui_profile,
        "surfaces": [
            {
                "name": surface.name,
                "source": surface.source,
                "elements": surface.elements,
            }
            for surface in ir.ui
        ],
    }

    return {"ui/structure.json": json.dumps(payload, indent=2, sort_keys=True) + "\n"}
