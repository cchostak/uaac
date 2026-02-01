"""Infrastructure artifact generator."""

from __future__ import annotations

import json
from typing import Dict

from uaac.ir.schema import ApplicationIR
from uaac.profiles import Profile


def generate(ir: ApplicationIR, deployment: Profile) -> Dict[str, str]:
    payload = {
        "ir_version": ir.version,
        "deployment": deployment.data,
    }

    return {
        "infra/outline.json": json.dumps(payload, indent=2, sort_keys=True) + "\n"
    }
