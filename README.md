# Phone Book — agentic-sdlc Milestone A sample

A deliberately tiny Python HTTP service used as the *vertical demo*
target. The driver `python3 main.py milestone-a run` clones this
folder into `.local_state/milestone_a/sample_repo/`, runs the BA →
Architect → Developer pipeline against the one-line ticket in
[`TICKET.md`](./TICKET.md), applies the resulting patch there, runs
ruff/bandit/pytest on the result, and opens a real GitHub PR.

## Why stdlib only?

The Milestone A tests assert `python3 -m pytest --collect-only`
succeeds inside this folder from a clean clone. To keep that true
without forcing every contributor to `pip install` anything, the
service uses **Python standard library only** (`http.server`,
`urllib.parse`, `dataclasses`, `json`, `unittest`-via-pytest). This
is not idiomatic GC code — it's the smallest possible thing that
still has a router, a service layer, a data layer, and a test suite.

## Layout

```
samples/phonebook/
├── pyproject.toml      # minimal — declares the package, pytest config
├── README.md           # this file
├── TICKET.md           # the one-line user story the demo runs against
├── phonebook/          # source
│   ├── __init__.py
│   ├── app.py          # HTTP handler with GET /people
│   └── store.py        # in-memory directory + Person dataclass
└── tests/              # pytest suite
    └── test_app.py
```

## What the ticket changes

Today `GET /people` returns the full directory. The TICKET asks for
a `?branch=<branch>` filter. After the developer agent runs, the
patch should add that filter (and a test for it).
