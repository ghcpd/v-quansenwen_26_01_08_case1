## Tasky API — New Contributor Tasks ✅

Welcome! This file lists small, well-scoped issues that are safe and friendly for first-time contributors.

Guidelines:
- Tasks are independent, low-risk, and have clear acceptance criteria.
- Create a PR with a short description and reference the task from the title (e.g., "fix: README port mismatch — closes #NN").
- Add/adjust tests where applicable. Tests should be deterministic and non-flaky.

---

### 1) README port mismatch (Very Easy) 🔧
- **Problem**: README's Quickstart runs `flask --app src.app run --port 8000` but `config.yaml` and defaults use port `5000`.
- **Files**: `README.md`, `config.yaml`, `src/config.py`
- **Acceptance criteria**:
  - README and `config.yaml` show the same default port (pick one and document why).
  - Add/update a short README note mentioning how to override the port with `PORT` env var.
  - Tests not required, but include a small CHANGELOG/commit note.
- **Labels**: good-first-issue, docs

---

### 2) Clarify AUTH env var semantics (Easy) 🔐
- **Problem**: `src/config.py` derives `AUTH_ENABLED` from `AUTH_DISABLED` (inverted logic), causing confusion.
- **Files**: `src/config.py`, tests (new)
- **Task**:
  - Change `AUTH_ENABLED` to be derived correctly (e.g., `AUTH_ENABLED = not _truthy(os.getenv('AUTH_DISABLED', 'false'))`) or explicitly support `AUTH_ENABLED` and `AUTH_DISABLED` with clear precedence.
  - Add unit tests verifying behavior when `AUTH_DISABLED` is set/unset.
- **Acceptance criteria**:
  - Behavior is intuitive and documented in README or a short comment.
  - Tests cover both env var set and unset cases.
- **Labels**: good-first-issue, tests

---

### 3) Add basic email validation (Very Easy) ✉️
- **Problem**: `src/services/userService.py` does not validate email addresses (`# TODO: validate email domain`).
- **Files**: `src/services/userService.py`, `tests/test_users.py`
- **Task**:
  - Add a simple validation (e.g., ensure `email` contains `@` and a domain part) and return `400` on invalid input.
  - Add tests verifying `POST /users` rejects invalid emails and accepts valid ones.
- **Acceptance criteria**:
  - New tests pass and are non-flaky.
  - Error messages are clear (use `abort(400, description=...)`).
- **Labels**: good-first-issue, tests

---

### 4) Fix user lookup bug (Easy) 🐛
- **Problem**: `src/storage.py::find_user_by_id` compares `user_id` to `name` (should compare to `id`). This makes `user_service.exists()` incorrect.
- **Files**: `src/storage.py`, `src/services/userService.py`, `tests/test_users.py`
- **Task**:
  - Fix `find_user_by_id` to compare `u.get('id') == user_id`.
  - Add tests that create a user and then assert `POST /tasks` with `userId` succeeds/fails appropriately.
- **Acceptance criteria**:
  - Tests that previously passed due to the bug now correctly exercise intended behavior.
  - No backward-incompatible external API change.
- **Labels**: good-first-issue, tests

---

### 5) Pagination edge cases and off-by-one fix (Easy) 📄
- **Problem**: `GET /tasks` contains off-by-one pagination and `page=0` yields negative slicing.
- **Files**: `src/api.py`, `tests/test_tasks.py`
- **Task**:
  - Add tests for `page=0`, `page=1`, and boundary conditions (e.g., exact multiples of `limit`).
  - Fix the pagination calculation (typical pattern: `start = (page-1)*limit; end = start + limit`) and ensure `page` must be >= 1.
- **Acceptance criteria**:
  - New tests demonstrate correct semantics and pass.
- **Labels**: good-first-issue, tests

---

### 6) Make `/tasks/<id>/complete` idempotent and correct (Easy) ✅
- **Problem**: `TaskService.complete_task` toggles `done` incorrectly (double toggle) resulting in unexpected results.
- **Files**: `src/services/task_service.py`, `tests/test_tasks.py`, `src/api.py`
- **Task**:
  - Ensure `complete_task` sets `done = True` (or follows README expectation) and is idempotent.
  - Add a test that calls the endpoint twice and asserts the task remains `done == True`.
- **Acceptance criteria**:
  - Tests show idempotent behavior; test for non-existent id returns appropriate error.
- **Labels**: good-first-issue, tests

---

### 7) Improve `parse_due` date parsing (Very Easy) 📅
- **Problem**: `src/utils.py::parse_due` handles `MM/DD/YYYY` incorrectly and has unclear behavior.
- **Files**: `src/utils.py`, `tests/test_tasks.py`
- **Task**:
  - Add tests for several date inputs: ISO (`YYYY-MM-DD`), `MM/DD/YYYY`, and `datetime` objects.
  - Normalize `MM/DD/YYYY` -> `YYYY-MM-DD` consistently and add docstring explaining accepted formats.
- **Acceptance criteria**:
  - Tests assert expected normalized output for each format.
- **Labels**: good-first-issue, tests

---

### 8) Make `new_id` behavior consistent (Very Easy) 🆔
- **Problem**: `utils.new_id` behaves inconsistently for blank vs non-blank prefixes.
- **Files**: `src/utils.py`, `tests/test_utils.py` (new)
- **Task**:
  - Add tests asserting format for a few prefixes and with no prefix.
  - Optionally, add a short comment documenting the format.
- **Acceptance criteria**:
  - Tests validate deterministic format (prefix + '-' + 8 hex chars).
- **Labels**: good-first-issue, tests

---

### 9) Remove flaky test(s) (Very Easy) 🧪
- **Problem**: `tests/test_flaky.py` contains a timing assertion that is flaky across environments.
- **Files**: `tests/test_flaky.py`
- **Task**:
  - Replace the timing assertion with a deterministic check (e.g., check `id` presence and that `createdAt` is parseable) or remove the file and merge assertions into other stable tests.
- **Acceptance criteria**:
  - Test suite becomes stable on common dev machines/CI.
- **Labels**: good-first-issue, tests, flaky

---

### 10) Documentation: CONTRIBUTING.md (Easy, non-code) 📝
- **Problem**: There is no `CONTRIBUTING.md` or short guidance for first-time contributors.
- **Files**: add `CONTRIBUTING.md` at repo root
- **Task**:
  - Add a short CONTRIBUTING file that describes how to run tests, branch naming, how to submit PRs, and where to find 'good first issues'.
- **Acceptance criteria**:
  - The file exists and is referenced from README (one sentence pointing to it).
- **Labels**: docs, good-first-issue

---

If you'd like, I can open PR templates or turn several of these into draft GitHub issues with suggested titles and templates. Tell me which tasks you want prioritized and I can prepare starter PR branches for them. 🎯
