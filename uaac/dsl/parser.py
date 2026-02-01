"""Parse a Python-like Intent DSL into a normalized representation."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Union
import ast


@dataclass(frozen=True)
class DslCall:
    path: str
    args: List[Any] = field(default_factory=list)
    keywords: Dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class DslAssign:
    target: str
    call: DslCall


DslStatement = Union[DslAssign, DslCall]


@dataclass(frozen=True)
class DslProgram:
    statements: List[DslStatement]

    def to_dict(self) -> Dict[str, Any]:
        items: List[Dict[str, Any]] = []
        for stmt in self.statements:
            if isinstance(stmt, DslAssign):
                items.append({
                    "kind": "assign",
                    "target": stmt.target,
                    "call": _call_to_dict(stmt.call),
                })
            else:
                items.append({
                    "kind": "call",
                    "call": _call_to_dict(stmt),
                })
        return {"statements": items}


def parse_dsl(text: str) -> DslProgram:
    module = ast.parse(text)
    statements: List[DslStatement] = []

    for node in module.body:
        if isinstance(node, ast.Assign):
            if len(node.targets) != 1 or not isinstance(node.targets[0], ast.Name):
                raise ValueError("Only simple name assignments are supported in DSL")
            target = node.targets[0].id
            call = _parse_call(node.value)
            statements.append(DslAssign(target=target, call=call))
        elif isinstance(node, ast.Expr) and isinstance(node.value, ast.Call):
            statements.append(_parse_call(node.value))
        else:
            raise ValueError(f"Unsupported DSL statement: {type(node).__name__}")

    return DslProgram(statements=statements)


def _parse_call(node: ast.AST) -> DslCall:
    if not isinstance(node, ast.Call):
        raise ValueError("Expected a call expression in DSL")
    path = _parse_call_path(node.func)
    args = [_parse_value(arg) for arg in node.args]
    keywords = {kw.arg: _parse_value(kw.value) for kw in node.keywords if kw.arg}
    return DslCall(path=path, args=args, keywords=keywords)


def _parse_call_path(node: ast.AST) -> str:
    parts: List[str] = []
    current = node
    while isinstance(current, ast.Attribute):
        parts.append(current.attr)
        current = current.value
    if isinstance(current, ast.Name):
        parts.append(current.id)
    else:
        raise ValueError("Unsupported call path in DSL")
    return ".".join(reversed(parts))


def _parse_value(node: ast.AST) -> Any:
    try:
        return ast.literal_eval(node)
    except Exception:
        return {"expr": ast.unparse(node)}


def _call_to_dict(call: DslCall) -> Dict[str, Any]:
    return {
        "path": call.path,
        "args": call.args,
        "keywords": call.keywords,
    }
