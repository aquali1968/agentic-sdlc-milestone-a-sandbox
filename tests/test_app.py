"""
Phone book — baseline tests (passing before the agentic pipeline runs).

The developer agent will extend this suite with tests for the new
``?branch=<branch>`` filter as part of fulfilling TICKET.md.
"""

from __future__ import annotations

import json
from http import HTTPStatus

from phonebook.app import handle_get_people
from phonebook.store import DIRECTORY


def test_get_people_returns_full_directory():
    status, body = handle_get_people("/people")
    assert status == HTTPStatus.OK

    payload = json.loads(body)
    assert isinstance(payload, list)
    assert len(payload) == len(DIRECTORY)


def test_get_people_payload_has_expected_shape():
    status, body = handle_get_people("/people")
    assert status == HTTPStatus.OK

    first = json.loads(body)[0]
    assert set(first) == {"id", "name", "branch", "email"}


def test_unknown_path_returns_404():
    status, _ = handle_get_people("/nope")
    assert status == HTTPStatus.NOT_FOUND
