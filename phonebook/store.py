"""
In-memory directory.

A real GC system would back this with LDAP or HR. For the Milestone A
vertical demo, a small literal list is enough — the point is to give
the developer agent something concrete to filter against.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any, Dict, List


@dataclass(frozen=True)
class Person:
    id: int
    name: str
    branch: str
    email: str

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


DIRECTORY: List[Person] = [
    Person(id=1, name="Alice Tremblay", branch="Policy",   email="alice.tremblay@example.gc.ca"),
    Person(id=2, name="Bob Singh",      branch="Policy",   email="bob.singh@example.gc.ca"),
    Person(id=3, name="Chen Wei",       branch="Digital",  email="chen.wei@example.gc.ca"),
    Person(id=4, name="Diane Roy",      branch="Finance",  email="diane.roy@example.gc.ca"),
    Person(id=5, name="Eli Cohen",      branch="Digital",  email="eli.cohen@example.gc.ca"),
]
