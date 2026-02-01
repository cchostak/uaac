"""Canonical IR schema and helpers."""

from .schema import ApplicationIR, Capability, Entity, Event, UISurface, ir_from_dsl

__all__ = [
    "ApplicationIR",
    "Capability",
    "Entity",
    "Event",
    "UISurface",
    "ir_from_dsl",
]
