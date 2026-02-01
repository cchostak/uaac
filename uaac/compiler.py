"""Compiler orchestration for UAAC."""

from __future__ import annotations

from pathlib import Path
import json
from typing import Dict, Iterable, List, Optional

from uaac.dsl import parse_dsl
from uaac.generators import (
    generate_backend,
    generate_database,
    generate_infra,
    generate_ui,
)
from uaac.ir import ApplicationIR, ir_from_dsl
from uaac.profiles import Profile


def compile_intent(
    intent_text: str,
    architecture: Profile,
    deployment: Optional[Profile],
    out_dir: str,
) -> List[str]:
    program = parse_dsl(intent_text)
    ir = ir_from_dsl(program)

    artifacts: Dict[str, str] = {}
    artifacts.update(_serialize_ir(ir))
    artifacts.update(generate_backend(ir, architecture))
    artifacts.update(generate_database(ir, architecture))
    artifacts.update(generate_ui(ir, architecture))
    if deployment is not None:
        artifacts.update(generate_infra(ir, deployment))

    artifacts["manifest.json"] = _manifest(ir, architecture, deployment)

    return _write_artifacts(out_dir, artifacts)


def _serialize_ir(ir: ApplicationIR) -> Dict[str, str]:
    payload = json.dumps(ir.to_dict(), indent=2, sort_keys=True) + "\n"
    return {"ir.json": payload}


def _manifest(ir: ApplicationIR, architecture: Profile, deployment: Optional[Profile]) -> str:
    manifest = {
        "ir_version": ir.version,
        "profiles": {
            "architecture": {
                "source": architecture.source,
                "data": architecture.data,
            },
            "deployment": None
            if deployment is None
            else {"source": deployment.source, "data": deployment.data},
        },
    }
    return json.dumps(manifest, indent=2, sort_keys=True) + "\n"


def _write_artifacts(out_dir: str, artifacts: Dict[str, str]) -> List[str]:
    root = Path(out_dir)
    root.mkdir(parents=True, exist_ok=True)

    written: List[str] = []
    for rel_path in sorted(artifacts.keys()):
        target = root / rel_path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(artifacts[rel_path])
        written.append(str(target))
    return written


def compile_from_files(
    intent_path: str,
    architecture: Profile,
    deployment: Optional[Profile],
    out_dir: str,
) -> List[str]:
    intent_text = Path(intent_path).read_text()
    return compile_intent(intent_text, architecture, deployment, out_dir)
