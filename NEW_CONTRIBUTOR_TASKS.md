# New Contributor Tasks for Tasky API ✅

Welcome! This file lists small, well-scoped, and safe issues that are perfect for first-time contributors. Each task is independent, includes where to look in code, suggested tests, and an idea of complexity/time. Label suggested issues `good-first-issue` and link tests when you open a PR.

---

## How to run the project & tests 🔧

1. Create & activate a virtualenv (Python 3.12+ recommended)
   ```bash
   python -m venv .venv
   source .venv/bin/activate    # or .venv\Scripts\activate on Windows
   pip install -r requirements.txt
   ```
2. Run tests:
   ```bash
   pytest -q
   ```
3. Run the API locally:
   ```bash
   flask --app src.app run --port 8000
   ```

> Tip: tests use a `client` fixture; running `pytest -q` is the fastest way to check your changes.

---

## Recommended starter tasks (safe + small) 🟢

### 1) Fix `find_user_by_id` (storage bug)
- Why: The method compares `u["name"]` to `user_id`, which is wrong and breaks `user` existence checks.
- Files to change: `src/storage.py` (function `find_user_by_id`)
- Suggested fix: compare `u.get("id") == user_id`.
- Tests to add/update: add a unit test to ensure `find_user_by_id` returns the user when you pass the real `id`. Also verify that creating a user and then creating a task using that `id` succeeds.
- Difficulty: Easy (10–30 minutes)
- Expected outcome: `POST /tasks` with `userId` created from a user now succeeds reliably.

### 2) Fix `parse_due` to return ISO date for `MM/DD/YYYY` inputs
- Why: `parse_due` currently returns `MM-DD-YYYY` for strings with slashes instead of `YYYY-MM-DD` expected by tests.
- Files to change: `src/utils.py` (`parse_due`) — prefer using `datetime.strptime` to normalize formats and return `YYYY-MM-DD`.
- Tests to add/update: in `tests/test_tasks.py` add/ensure tests for both `"2026-01-05"` and `"01/05/2026"` return `"2026-01-05"`.
- Difficulty: Easy (20–45 minutes)
- Expected outcome: date parsing tests pass and more formats are handled robustly.

### 3) Fix pagination off-by-one in `GET /tasks`
- Why: Current `list_tasks` uses `start = page * limit`, which makes page=1 return the second page.
- Files to change: `src/api.py` in `list_tasks` (change to `start = (page - 1) * limit`). Optionally add validation for `page < 1`.
- Tests to add/update: `tests/test_tasks.py::test_list_tasks_pagination_first_page` should continue to expect first page to have `limit` items; add a test for `page=0` to return 400 or default to 1.
- Difficulty: Easy (15–30 minutes)

### 4) Fix `complete_task` toggle bug in `TaskService`
- Why: The service toggles `done` and then un-sets it again — result is always false.
- Files to change: `src/services/task_service.py` (logic inside `complete_task`). Simplify to set `t['done'] = True` when completing, or toggle and keep that result.
- Tests to add/update: `tests/test_tasks.py::test_complete_marks_done_true` should pass (assert `task['done'] is True`). Add a test to verify consecutive calls toggle or are idempotent (specify expected behavior in PR description).
- Difficulty: Easy (15–30 minutes)

### 5) Remove or fix flaky timing test
- Why: `tests/test_flaky.py::test_created_at_is_recentish` asserts request time < 1ms — unreliable and frequently failing on CI.
- Files to change: `tests/test_flaky.py` — replace timing assertion with a stable check, e.g., assert response contains `id` and `createdAt` (valid ISO), or remove the test.
- Difficulty: Easy (10–20 minutes)
- Expected outcome: more reliable test suite.

### 6) Implement simple email validation in user creation
- Why: There's a TODO to "validate email domain". A small validation (contains '@' and something after) improves data quality.
- Files to change: `src/services/userService.py` (`create`), optionally add a small helper in `src/utils.py`.
- Tests to add/update: Add tests ensuring creating a user with an invalid email returns 400 or the service returns a controlled error/message.
- Difficulty: Easy (20–45 minutes)

### 7) Improve `_dump_to_file` error handling (don’t swallow exceptions)
- Why: The function silently swallows exceptions which hides persistence problems.
- Files to change: `src/storage.py` (`_dump_to_file`) — log or re-raise exceptions or print the exception text.
- Tests to add/update: simulate a filesystem error (e.g., using a non-writable path) and assert `_dump_to_file` prints/logs an error message or raises.
- Difficulty: Easy → Medium (30–60 minutes)

---

## Small docs / non-code tasks (great first PRs) 📄

- Add `CONTRIBUTING.md` that explains local setup + how to run tests + preferred PR process (link to tests to run, how to run linter if added).
- Add `NEW_CONTRIBUTOR_TASKS.md` (this file) to repo root and reference it from README.
- Add a short `ISSUE_TEMPLATE` (Good first issue template) to `.github/ISSUE_TEMPLATE/` to collect the steps for newcomers.

These tasks are primarily documentation and are safe to do without changing runtime behavior.

---

## How to prepare a PR (suggested checklist) ✅

1. Create an issue describing what you plan to change, link relevant tests.
2. Fork and create a branch `fix/<short-desc>`.
3. Add tests demonstrating the failing/incorrect behavior (if applicable).
4. Implement the minimal change to make tests pass.
5. Run `pytest -q` locally and ensure no other tests regress.
6. Add a concise PR description listing what you changed and why and mention that this is a `good-first-issue`.

---

## Notes & pointers 💡

- Files that are good to scan when making changes: `src/api.py`, `src/services/*.py`, `src/storage.py`, `src/utils.py`, `tests/*`.
- Keep changes small and include tests. If a proposed change touches a project-wide convention (e.g., field names like `createdAt` vs `created_at`), open an issue first to discuss.

---

If you'd like, I can open a few of these as example PRs with tests to show the pattern for future contributors — say which task you'd like me to start with. 👋
