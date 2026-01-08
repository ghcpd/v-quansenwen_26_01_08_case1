# New-contributor task suggestions — Tasky API

This repository is small and intentionally simple. Below are a set of safe, well-scoped improvements that are good first issues for new contributors. Each entry has a short motivation, an easy implementation plan, the files to edit, and suggested tests.

---

## 1) Fix README Quickstart (very easy, ~10–20 minutes) ✅
- Why: README's examples mention a different default port than the app's `PORT` setting and the Quickstart can be clearer about running tests.
- Steps:
  1. Update the `Quickstart` commands and port in `README.md` so they match the code/config (or mention both options).
  2. Add a short line explaining how to run tests (`pytest`).
- Files: `README.md`
- Tests: none
- Good for: first-time docs contribution and learning the project locally.

## 2) Add a CONTRIBUTING.md (very easy, ~20–40 minutes) ✅
- Why: New contributors appreciate a CONTRIBUTING guide with setup, lint/test commands, and how to open a PR.
- Steps:
  1. Create `CONTRIBUTING.md` with repo quickstart, how to run tests, and a short note about small-first PRs.
- Files: `CONTRIBUTING.md`
- Tests: none

## 3) Add a GitHub Actions workflow to run tests (easy, ~30–60 minutes) ✅
- Why: Automated tests on push/PR give confidence to newcomers and maintainers.
- Steps:
  1. Add `.github/workflows/python-tests.yml` that checks out the repo, sets up Python, installs `pip install -r requirements.txt`, and runs `pytest`.
- Files: `.github/workflows/python-tests.yml`
- Tests: none (workflow runs tests)

## 4) Fix `storage.find_user_by_id` (easy, ~30–60 minutes) ✅
- Why: Current function compares the query to the user's `name` instead of `id`. This breaks `UserService.exists()` and can confuse callers.
- Steps:
  1. Change the comparison to `if u.get("id") == user_id:` in `src/storage.py`.
  2. Add a unit test that creates a user and asserts `user_service.exists(user_id)` is true and that creating a task for that id works.
- Files: `src/storage.py`, add test in `tests/test_users.py` or `tests/test_tasks.py`.
- Tests: add `test_user_exists_by_id` and ensure `test_create_task_for_existing_user` still passes.

## 5) Make `/tasks` pagination correct (easy, ~30–60 minutes) ✅
- Why: The current pagination uses `start = page * limit` which makes `page=1` return the second page instead of the first.
- Steps:
  1. Change the slice to `start = (page - 1) * limit` in `src/api.py`.
  2. Add a test asserting page 1 returns 20 items and page 2 returns the remaining items.
- Files: `src/api.py`, `tests/test_tasks.py` (add one assertion for page 2).
- Tests: add `test_list_tasks_pagination_second_page`.

## 6) Fix `TaskService.complete_task` logic (easy, ~30–60 minutes) ✅
- Why: The service currently toggles `done` twice, so completing a task never leaves it marked done.
- Steps:
  1. Set `t["done"] = True` (or toggle once) and then update via storage.
  2. Ensure the existing `test_complete_marks_done_true` still passes.
- Files: `src/services/task_service.py`.
- Tests: none new (verify existing test passes).

## 7) Fix `parse_due` date parsing (easy, ~30–45 minutes) ✅
- Why: `parse_due("MM/DD/YYYY")` currently produces the wrong order; tests expect `YYYY-MM-DD`.
- Steps:
  1. Update `src/utils.py` so `"01/05/2026"` → `"2026-01-05"`.
  2. Run the parametrized `test_due_date_parsing` to confirm both formats pass.
- Files: `src/utils.py`, tests already in `tests/test_tasks.py`.
- Tests: none new (existing parametrized test should pass).

## 8) Remove or fix the flaky timing test (very easy, ~10–20 minutes) ✅
- Why: `tests/test_flaky.py::test_created_at_is_recentish` asserts that a request takes <0.001s which is unrealistic and flaky on CI.
- Steps:
  1. Replace the timing assertion with a stable check (for example, assert the created response contains `id` and `createdAt`), or mark the test xfail/skip with a comment.
- Files: `tests/test_flaky.py`.
- Tests: make the test deterministic.

## 9) Small code cleanup: rename `listUsers` to `list_users` (very easy, ~15–30 minutes) ✅
- Why: Aligns with Python naming conventions and keeps the codebase consistent.
- Steps:
  1. Rename the function in `src/api.py` and update any internal references (no external change to routes).
  2. Run tests.
- Files: `src/api.py`.
- Tests: none new.

## 10) Add a tiny issue/PR template and label guidance (very easy, ~15–30 minutes)
- Why: Templates help newcomers file useful issues and PRs.
- Steps:
  1. Add `.github/ISSUE_TEMPLATE/` files for bug and feature templates and a simple `PULL_REQUEST_TEMPLATE.md`.
  2. Add a short note in `CONTRIBUTING.md` about using the `good first issue` label.
- Files: `.github/ISSUE_TEMPLATE/`, `.github/PULL_REQUEST_TEMPLATE.md`, `CONTRIBUTING.md`.

---

Notes and priorities
- Start with documentation and CI (items 1–3) to improve contributor experience immediately.
- Next, pick a single small bug fix (items 4–8) — each one is small, has a clear test impact, and can be validated with the existing test suite.
- When opening issues, include the short implementation steps above and link to the failing test (if any) so maintainers can triage quickly.

If you want, I can open and apply one of the easier fixes (docs, tests, or the `find_user_by_id` bug) as a demonstration — tell me which to implement. 