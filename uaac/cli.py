"""UAAC CLI entrypoint."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Optional

from uaac.compiler import compile_from_files
from uaac.profiles import load_profile


DEFAULT_INTENT = """window = App.window()\nsettings = App.menu.add([\"about\", \"version\"])\n"""


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(prog="uaac")
    subparsers = parser.add_subparsers(dest="command", required=True)

    init_parser = subparsers.add_parser("init", help="Initialize a sample intent workspace")
    init_parser.add_argument("--force", action="store_true", help="Overwrite files if they exist")

    compile_parser = subparsers.add_parser("compile", help="Compile intent into artifacts")
    compile_parser.add_argument("--intent", default="intent.dsl", help="Path to intent DSL")
    compile_parser.add_argument("--architecture", default=None, help="Path to architecture profile")
    compile_parser.add_argument("--deployment", default=None, help="Path to deployment profile")
    compile_parser.add_argument("--out", default="out", help="Output directory")
    compile_parser.add_argument(
        "--no-deployment",
        action="store_true",
        help="Skip deployment profile and infra generation",
    )

    args = parser.parse_args(argv)

    if args.command == "init":
        _init_workspace(Path.cwd(), force=args.force)
        return 0

    if args.command == "compile":
        architecture = load_profile(args.architecture, "architecture.yaml", "architecture")
        deployment = None
        if not args.no_deployment:
            deployment_path = args.deployment
            if deployment_path in ("", "none", "-"):
                deployment_path = None
            deployment = load_profile(deployment_path, "deployment.yaml", "deployment")
        compile_from_files(args.intent, architecture, deployment, args.out)
        return 0

    return 1


def _init_workspace(root: Path, force: bool) -> None:
    intent_path = root / "intent.dsl"
    arch_path = root / "architecture.yaml"
    deploy_path = root / "deployment.yaml"

    _write_file(intent_path, DEFAULT_INTENT, force)
    _write_file(arch_path, _default_profile_text("architecture.yaml"), force)
    _write_file(deploy_path, _default_profile_text("deployment.yaml"), force)


def _default_profile_text(filename: str) -> str:
    profile_path = Path(__file__).with_name("profiles") / filename
    return profile_path.read_text()


def _write_file(path: Path, content: str, force: bool) -> None:
    if path.exists() and not force:
        return
    path.write_text(content)
