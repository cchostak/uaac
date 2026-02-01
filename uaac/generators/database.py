"""Database artifact generator."""

from __future__ import annotations

import json
from typing import Dict

from uaac.ir.schema import ApplicationIR
from uaac.profiles import Profile


def generate(ir: ApplicationIR, architecture: Profile) -> Dict[str, str]:
    payload = {
        "ir_version": ir.version,
        "data_access": architecture.data.get("architecture", {}).get("data_access", {}),
        "entities": [
            {"name": entity.name, "fields": entity.fields} for entity in ir.entities
        ],
    }

    return {
        "database/schema.json": json.dumps(payload, indent=2, sort_keys=True) + "\n"
    }
