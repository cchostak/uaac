"""Backend artifact generator."""

from __future__ import annotations

import json
from typing import Dict

from uaac.ir.schema import ApplicationIR
from uaac.profiles import Profile


def generate(ir: ApplicationIR, architecture: Profile) -> Dict[str, str]:
    endpoints = [
        {
            "capability": cap.name,
            "path": "/" + cap.name.lower().replace(".", "/"),
            "method": "POST",
        }
        for cap in ir.capabilities
    ]

    payload = {
        "ir_version": ir.version,
        "architecture": architecture.data,
        "capabilities": [cap.name for cap in ir.capabilities],
        "endpoints": endpoints,
    }

    return {
        "backend/summary.json": json.dumps(payload, indent=2, sort_keys=True) + "\n"
    }
