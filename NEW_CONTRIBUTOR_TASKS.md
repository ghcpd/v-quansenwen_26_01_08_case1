# Tasky — New contributor tasks (good-first-issues)

This file lists small, well-scoped tasks that are safe for first-time contributors. Each item includes: why it matters, exact files to change, a short step-by-step, suggested tests/acceptance criteria, and an estimated time-to-complete.

Quick start
- Run the test-suite: `pytest -q`
- Run the app locally (bash):
  - PORT from codebase: `PORT=5000 flask --app src.app run`
  - or follow the README but prefer the project default when changing code
- Run a single test: `pytest tests/test_flaky.py::test_created_at_is_recentish -q`

How to pick a task
1. Choose a task labelled **very easy / easy** below.
2. Comment on the GitHub issue (ask for assignment if you'd like it reserved).
3. Open a small PR with a single, focused change + tests.

Table of prioritized starter tasks

| # | Task (file) | Difficulty | Est. time | Outcome / acceptance criteria |
|---:|---|---:|---:|---|
| 1 | Fix flaky timing test (tests/test_flaky.py) | Very easy | 15–30m | Test is deterministic and CI-stable; remove or relax brittle timing assertion; all tests pass locally. |
| 2 | Add unit test for user lookup bug (src/storage.py) | Very easy | 20–40m | New test proves current bug (failing) and is marked as a blocker for a follow-up fix. |
| 3 | Update README inaccuracies (README.md) | Very easy | 15–30m | README's port, auth and persistence docs match code; add a curl example. |
| 4 | Improve due-date parsing edge cases (src/utils.py + tests) | Easy | 45–90m | Add/adjust tests for `parse_due` (MM/DD/YYYY -> YYYY-MM-DD) and fix implementation; tests pass. |
| 5 | Add test for pagination edge-case (src/api.py) | Easy | 30–60m | Add test for page=0 and page=1 semantics; reveal off-by-one bug (failing test). |
| 6 | Small storage bugfix: find_user_by_id (src/storage.py) | Easy | 45–90m | Fix function to compare `id` field; add tests; no behavioral regressions. |
| 7 | Add CONTRIBUTING + first-timer issue template (repo root) | Very easy | 30–60m | New `CONTRIBUTING.md` + `.github/ISSUE_TEMPLATE/first-timers.md`; instructions to run tests and PR checklist. |
| 8 | Normalize JSON field names (small mapping function) (src/models.py + storage) | Medium | 2–4h | Add mapping/adapter and tests so API returns consistent snake_case or camelCase (decide and document). |
| 9 | Add a `make`/task script or `tox`/GitHub Action to run tests on push | Medium | 1–3h | CI workflow that runs `pytest` on Linux; simple GitHub Actions YAML + README badge. |

Recommended first PRs (starter patches)
- Remove the brittle timing assertion in `tests/test_flaky.py` and replace it with a robust check that the created timestamp is recent (parse ISO and assert within 5s).
- Add a unit test in `tests/test_storage.py` that demonstrates `find_user_by_id` returns users by `id` (currently it compares against `name`).
- Small README fix: align the Quickstart port and the Auth section with the actual behavior in `src/config.py` and `src/api.py` and add a curl example for creating a user.

Concrete task templates (copy into a new GitHub issue)

---
Title: fix flaky timing assertion in tests/test_flaky.py (good first issue)

Description
- The test `test_created_at_is_recentish` asserts a wall-clock duration < 1ms which is flaky on CI.
- Replace the timing-based assertion with a deterministic check: parse the response's `createdAt` and assert it's within a small tolerance of now (e.g. 5s), or remove timing entirely.

Files to change
- tests/test_flaky.py

Steps
1. Run the failing test locally: `pytest tests/test_flaky.py::test_created_at_is_recentish -q`
2. Replace the timing assertion with an ISO timestamp parse and a tolerance check.
3. Run the full test-suite and update the PR description explaining why this is safer.

Acceptance criteria
- The test is no longer flaky; CI passes consistently.
- No production code changes required.

Suggested test diff (starter)

```python
# replace the timing assertion with:
from datetime import datetime, timezone

tu = client.post("/users", json={"name": "Clock"}).get_json()
created = datetime.fromisoformat(tu["createdAt"])  # or parse as needed
assert abs((datetime.now(timezone.utc) - created).total_seconds()) < 5
assert "id" in tu
```

---
Title: add unit test for `find_user_by_id` and demonstrate bug (good first issue)

Description
- `src/storage.py::find_user_by_id` currently compares `name` to the provided `id`.
- Add a test that creates a user and asserts `find_user_by_id(id)` returns that user (this test should fail until the bug is fixed).

Files to change
- tests/test_storage.py (new)
- tests/test_users.py (optional helper)

Steps
1. Add the test that inserts a user via the public API and then calls the internal storage function (or call `/users` then `/users` to validate behavior).
2. Run tests; the new test should fail (document in the issue so maintainers can triage).

Acceptance criteria
- Test demonstrates the bug with minimal scope.
- A separate PR fixes the bug (compare `u.get('id')`), with a passing test.

Starter test snippet

```python
def test_find_user_by_id_uses_id(storage):
    u = storage.insert_user({"id": "u-1", "name": "X", "email": "x@x.com"})
    assert storage.find_user_by_id(u["id"]) is u
```

Developer-friendly guidance (for maintainers adding issues)
- Mark issues with: `good first issue`, `help wanted`, and an estimate label like `<=30min`.
- Provide a minimal reproduction, the exact file/line pointers, and a one-sentence acceptance test.
- If a fix touches public behavior, include a short migration note (example: field-name normalization).

PR checklist for contributors ✅
- [ ] I ran the test(s) I added/changed: `pytest -q` or `pytest path::test -q`
- [ ] My change includes a focused unit test or updates an existing test to be deterministic
- [ ] My PR description explains *why* the change is safe for a first-time contributor
- [ ] I followed existing code style and kept changes minimal

Maintainer tips (very short)
- Prefer adding a failing test first for behavioral bugs — this lowers risk and helps contributors.
- Provide a tiny starter branch or `--git-buddy` label if you want to mentor directly.

Where to start (suggested order)
1. Fix flaky test (low friction, quick feedback)
2. Add failing test for `find_user_by_id` (small assertion change)
3. README fixes & small docs (helpful for onboarding)
4. Small bug fixes with tests (due-date parsing, storage lookup)

If you'd like, I can open the first PR (flaky test fix) with a tiny change + test — say the word and I will proceed.
