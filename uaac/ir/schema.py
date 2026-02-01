"""Canonical Application IR schema."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List

from uaac.dsl.parser import DslAssign, DslCall, DslProgram


@dataclass(frozen=True)
class Capability:
    name: str
    source: str


@dataclass(frozen=True)
class Entity:
    name: str
    fields: Dict[str, str] = field(default_factory=dict)


@dataclass(frozen=True)
class Event:
    name: str
    payload: Dict[str, str] = field(default_factory=dict)


@dataclass(frozen=True)
class UISurface:
    name: str
    source: str
    elements: List[str] = field(default_factory=list)


@dataclass(frozen=True)
class ApplicationIR:
    version: str
    capabilities: List[Capability] = field(default_factory=list)
    entities: List[Entity] = field(default_factory=list)
    events: List[Event] = field(default_factory=list)
    ui: List[UISurface] = field(default_factory=list)
    sources: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "version": self.version,
            "capabilities": [
                {"name": cap.name, "source": cap.source} for cap in self.capabilities
            ],
            "entities": [
                {"name": ent.name, "fields": ent.fields} for ent in self.entities
            ],
            "events": [
                {"name": evt.name, "payload": evt.payload} for evt in self.events
            ],
            "ui": [
                {
                    "name": surface.name,
                    "source": surface.source,
                    "elements": surface.elements,
                }
                for surface in self.ui
            ],
            "sources": self.sources,
        }


def ir_from_dsl(program: DslProgram) -> ApplicationIR:
    capabilities: List[Capability] = []
    ui: List[UISurface] = []

    for stmt in program.statements:
        if isinstance(stmt, DslAssign):
            if stmt.call.path.startswith("App."):
                capabilities.append(
                    Capability(name=stmt.call.path, source=f"assign:{stmt.target}")
                )
            ui.append(
                UISurface(
                    name=stmt.target,
                    source=stmt.call.path,
                    elements=_infer_elements(stmt.call),
                )
            )
        elif isinstance(stmt, DslCall):
            if stmt.path.startswith("App."):
                capabilities.append(Capability(name=stmt.path, source="expr"))

    capabilities = sorted(capabilities, key=lambda cap: cap.name)
    ui = sorted(ui, key=lambda surface: surface.name)

    return ApplicationIR(
        version="1.0",
        capabilities=capabilities,
        entities=[],
        events=[],
        ui=ui,
        sources={"dsl": program.to_dict()},
    )


def _infer_elements(call: DslCall) -> List[str]:
    if not call.args:
        return []
    first = call.args[0]
    if isinstance(first, list) and all(isinstance(item, str) for item in first):
        return first
    return []
