"""
Tiny HTTP service exposing the phone book directory.

Today: a single endpoint, ``GET /people``, returns the full
directory as JSON.

TICKET.md asks the developer to add a ``?branch=<branch_name>`` query
filter. The current handler intentionally does NOT support it — that
is the work the agentic pipeline must produce.

Stdlib only: no Flask, no FastAPI. The handler is exposed as a pure
function (``handle_get_people``) so tests can call it directly
without binding a port.
"""

from __future__ import annotations

import json
from http import HTTPStatus
from typing import List
from urllib.parse import parse_qs, urlparse

from phonebook.store import DIRECTORY, Person


def _to_payload(people: List[Person]) -> bytes:
    return json.dumps([p.to_dict() for p in people]).encode("utf-8")


def handle_get_people(raw_path: str) -> tuple[int, bytes]:
    """
    Render the directory response for ``GET <raw_path>``.

    Returns a ``(status_code, body_bytes)`` tuple so the caller —
    a real HTTP server, a test, or the future patch from the
    developer agent — can decide what to do with it.

    Today: ignores the query string and returns the full directory.
    Future ticket: respect ``?branch=<branch>``.
    """
    parsed = urlparse(raw_path)
    if parsed.path != "/people":
        return HTTPStatus.NOT_FOUND, b"not found"

    query_params = parse_qs(parsed.query)
    branch_filter = query_params.get('branch', [None])[0]

    if branch_filter:
        filtered_people = [person for person in DIRECTORY if person.branch == branch_filter]
        return HTTPStatus.OK, _to_payload(filtered_people)
    else:
        return HTTPStatus.OK, _to_payload(DIRECTORY)
