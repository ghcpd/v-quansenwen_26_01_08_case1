# New Contributor Tasks - Tasky API

Welcome to the Tasky project! This document identifies improvement opportunities suitable for first-time contributors. Each task is scoped to be independent, easy to understand, and impactful for the codebase.

---

## 🐛 Bug Fixes

### 1. Fix Port Mismatch in Documentation
**Difficulty:** Trivial | **Scope:** Configuration  
**Files:** `README.md`, `config.yaml`

**Issue:**
- README states the API runs on port `8000` (line 14)
- `config.yaml` specifies port `5000` (line 3)
- `config.py` defaults to port `5000` (line 14)

**Expected Outcome:**
Decide on a single port and update all references for consistency. Recommend using port `8000` as stated in the quickstart for user convenience.

**Why it's good for newcomers:** 
- Touches only documentation and configuration files
- No code logic changes
- High impact on developer experience
- Clear what "done" means

---

### 2. Fix Config Variable Naming Inconsistency
**Difficulty:** Easy | **Scope:** Configuration bug  
**Files:** `config.py`, `storage.py`

**Issue:**
- Documentation mentions `PERSIST=1` to enable data persistence
- `config.py` sets `CACHE_TTL_SECONDS` but the comment says it's in minutes (line 12)
- Setting name suggests seconds but value is actually minutes (inconsistent naming)

**Expected Outcome:**
Either rename `CACHE_TTL_SECONDS` to `CACHE_TTL_MINUTES` or update the documentation to clarify the actual unit.

**Why it's good for newcomers:**
- Single file change
- Clear before/after behavior
- Catches naming convention violations
- Good practice in configuration management

---

### 3. Fix Inverted AUTH_DISABLED Logic
**Difficulty:** Easy | **Scope:** Configuration bug  
**Files:** `config.py`, `api.py`

**Issue:**
- Environment variable is named `AUTH_DISABLED`
- But in `config.py` line 15, it's converted to `AUTH_ENABLED` with inverted logic
- This is confusing: `AUTH_DISABLED=true` actually enables auth (opposite of what the name suggests)

**Expected Outcome:**
Rename the config setting to match the environment variable semantics, or reverse the logic. Document the expected behavior clearly.

**Why it's good for newcomers:**
- Single file fix with clear before/after
- Good practice in boolean variable naming
- No cascading changes needed
- Easy to test

---

### 4. Fix Pagination Off-by-One Bug
**Difficulty:** Easy | **Scope:** Logic bug  
**Files:** `src/api.py` (lines 58-66)

**Issue:**
- Pagination calculation uses `start = page * limit` which causes off-by-one error
- Example: `page=1, limit=20` returns items 20-40 instead of 0-20
- Standard pagination expects `page=1` to return the first page

**Expected Outcome:**
Change pagination to use `start = (page - 1) * limit` for standard behavior.

**Acceptance Criteria:**
- Write or update tests to verify page 1 returns items 0-19, page 2 returns items 20-39, etc.
- Ensure test covers the edge case of `page=0`

**Why it's good for newcomers:**
- Small, focused change with high impact
- Clear test cases to validate
- Isolated from other functionality
- Good introduction to pagination patterns

---

### 5. Fix Task Completion Double-Toggle Logic Bug
**Difficulty:** Easy | **Scope:** Logic bug  
**Files:** `src/services/task_service.py` (lines 47-53)

**Issue:**
- `complete_task()` toggles done status, then if done is True, it sets it back to False
- This means completing a task always leaves it incomplete
- Code logic: lines 47-50 toggle the done status, then lines 51-52 undo it if the task is now done

**Expected Outcome:**
Remove the redundant if-block that negates the toggle. Task should be marked as done when completed.

**Acceptance Criteria:**
- Test confirms that calling `/tasks/{id}/complete` on an undone task marks it as done
- Calling it again marks it as undone (proper toggle behavior)

**Why it's good for newcomers:**
- Clear, isolated bug with obvious fix
- Good test case already exists in `test_tasks.py:test_complete_marks_done_true()`
- Introduces debugging and test-driven fixes
- Safe to fix without side effects

---

### 6. Fix User Lookup Using Name Instead of ID
**Difficulty:** Easy | **Scope:** Data access bug  
**Files:** `src/storage.py` (lines 47-51), `src/services/userService.py` (line 23)

**Issue:**
- `find_user_by_id()` compares `u.get("name") == user_id` instead of `u.get("id") == user_id`
- This causes it to find users by name instead of by ID
- Users and tasks are being created with ID fields, but lookups use name

**Expected Outcome:**
Fix comparison to use `u.get("id") == user_id` consistently.

**Acceptance Criteria:**
- Create test that verifies a user can be found by their actual ID
- Ensure `create_task()` correctly validates that a user exists using their ID

**Why it's good for newcomers:**
- Single line fix
- Clear test case to validate
- Highlights the importance of consistent ID management
- Foundational for data integrity

---

## 📝 Documentation & Comments

### 7. Document Environment Variables and Configuration
**Difficulty:** Easy | **Scope:** Documentation  
**Files:** New file `docs/CONFIGURATION.md`, updates to `README.md`

**Expected Outcome:**
Create a configuration documentation file that lists all environment variables, their purposes, default values, and examples.

**Suggested Content:**
```
- PERSIST (default: 0)
- DATAFILE (default: ./data/db.json)
- AUTH_DISABLED (default: false)
- PORT (default: 5000)
- VERSION
- APP_NAME
- CACHE_TTL_SECONDS
- FLAGS (default: search,soft_delete)
```

**Why it's good for newcomers:**
- Improves developer experience
- No code changes needed
- Reference material for the codebase
- Good introduction to documentation standards

---

### 8. Add Comments Explaining Service Architecture
**Difficulty:** Easy | **Scope:** Code documentation  
**Files:** `src/api.py`, `src/services/task_service.py`, `src/services/userService.py`

**Issue:**
- Codebase has comments like "tight coupling between API and service" and "tight coupling to global DB" but architecture reasoning is unclear

**Expected Outcome:**
Add module-level docstrings explaining:
- Why the service layer exists
- How it interacts with storage
- Any known architectural limitations or future improvements

**Why it's good for newcomers:**
- Improves code clarity
- Introduces best practices for docstrings
- No functional changes
- Helps future contributors understand intent

---

## 🧹 Code Cleanup

### 9. Remove Unused Variable in Search Tasks Endpoint
**Difficulty:** Trivial | **Scope:** Code hygiene  
**Files:** `src/api.py` (lines 75-83)

**Issue:**
- `search_tasks()` reads `userId` parameter but never uses it
- Line 77: `_ = userId` shows it's intentionally ignored
- Comment says "claims to do fuzzy search, but only checks title and ignores userId"

**Expected Outcome:**
Remove the unused `userId` parameter assignment, or implement filtering by userId if that's the intended behavior.

**Suggested approach:** Remove the parameter for now (line 76) and the assignment (line 77) since feature isn't implemented.

**Why it's good for newcomers:**
- Trivial change
- Good code hygiene practice
- Shows how to clean up dead code
- Safe refactoring with no logic changes

---

### 10. Remove Unused Payload Variable in Complete Task
**Difficulty:** Trivial | **Scope:** Code hygiene  
**Files:** `src/api.py` (lines 69-71)

**Issue:**
- `complete_task()` reads the request payload but doesn't use it
- Line 70: `_ = payload` shows it's intentionally ignored
- Comment notes that "payload.completed is ignored"

**Expected Outcome:**
Remove the unused `request.get_json()` call entirely since the endpoint ignores the payload.

**Why it's good for newcomers:**
- Single line removal
- Improves API clarity
- Good practice in minimalist code
- No functional changes

---

### 11. Consolidate Duplicated Field Name Handling
**Difficulty:** Medium | **Scope:** Code duplication  
**Files:** `src/api.py`, `src/services/task_service.py`, `src/services/userService.py`

**Issue:**
- Multiple functions accept field names in different formats:
  - `userId` vs `user_id` (api.py:36, task_service.py:17)
  - `email` vs `mail` (userService.py:7)
  - `due` vs `dueDate` (task_service.py:20)
  - `title` vs `name` (task_service.py:13)
  - `fullName` vs `name` (userService.py:6)

**Expected Outcome:**
Create a utility function that normalizes these field names consistently, or choose a canonical field name and update all endpoints to use it.

**Suggested Approach:** Create `src/utils.py` helper like:
```python
def get_or_alias(data: dict, *keys):
    """Return first matching key value, checking alternatives."""
    for key in keys:
        if key in data:
            return data.get(key)
    return None
```

**Why it's good for newcomers:**
- Teaches DRY (Don't Repeat Yourself) principle
- Moderate complexity - good practice task
- Clear improvement with measurable impact
- Can be done incrementally

---

## ✅ Testing Improvements

### 12. Add Test for Edge Case: Page Zero Pagination
**Difficulty:** Easy | **Scope:** Test coverage  
**Files:** `tests/test_tasks.py`

**Issue:**
- Comment in `api.py` line 63 notes: "edge-case bug: page=0 yields weird slicing"
- When `page=0`, calculation produces negative indexes which behave unexpectedly
- No test covers this edge case

**Expected Outcome:**
Add test case that verifies behavior when `page=0` is passed. Document expected behavior (should it error, or default to page 1?).

**Suggested Test:**
```python
def test_pagination_page_zero_handling(client):
    # Create test data and verify page=0 behavior
    # Either returns empty, defaults to page 1, or errors with 400
```

**Why it's good for newcomers:**
- Introduction to edge case testing
- Identifies edge case behavior to spec
- Helps document API contract
- Good test writing practice

---

### 13. Add Test for Due Date Parsing
**Difficulty:** Easy | **Scope:** Test coverage  
**Files:** `tests/test_tasks.py`

**Issue:**
- `test_due_date_parsing()` in test_tasks.py has a weak assertion
- Comment says "weak assertion; still fails for one format"
- Current test doesn't verify all date formats work correctly

**Expected Outcome:**
Expand the test to cover:
- ISO format (YYYY-MM-DD)
- US format (MM/DD/YYYY)
- Any other formats mentioned in comments
- Verify all formats produce consistent output

**Why it's good for newcomers:**
- Teaches parameterized testing
- Good introduction to data format handling
- Improves test coverage
- Helps identify bugs through comprehensive testing

---

### 14. Add Test Coverage for User Service
**Difficulty:** Easy | **Scope:** Test coverage  
**Files:** New tests in `tests/test_users.py`

**Issue:**
- `UserService` methods like `exists()` aren't fully tested
- No test verifies that `find_user_by_id()` actually works correctly

**Expected Outcome:**
Add tests for:
- Creating a user and verifying it can be found by ID
- Verify `user_service.exists(user_id)` returns True for created users
- Verify `exists()` returns False for non-existent users

**Suggested Tests:**
```python
def test_user_service_find_by_id(client):
    # Create user and verify it can be found by ID

def test_user_service_exists(client):
    # Test exists() method returns correct boolean
```

**Why it's good for newcomers:**
- Introduces service layer testing
- Clear acceptance criteria
- Helps catch bugs in user lookup logic
- Good test organization practice

---

### 15. Remove Flaky Timing Test
**Difficulty:** Trivial | **Scope:** Test maintenance  
**Files:** `tests/test_flaky.py`

**Issue:**
- `test_created_at_is_recentish()` has flaky timing assertion
- Comment says "flaky timing test; relies on string parsing and wall clock"
- Test assumes a request takes < 1ms which is unreliable on slow systems

**Expected Outcome:**
Either:
- Remove the timing assertion entirely (keep just the `"id" in u` check), or
- Replace with a more robust assertion that doesn't depend on wall clock
- Mark as xfail (expected to fail) with clear documentation

**Why it's good for newcomers:**
- Teaches test reliability concepts
- Good practice in avoiding flaky tests
- Single file change
- Clear improvement to CI/CD health

---

## 🚀 Feature Enhancements (Optional)

### 16. Implement Soft Delete Functionality
**Difficulty:** Medium | **Scope:** Feature implementation  
**Files:** `src/services/task_service.py`, `src/storage.py`, `src/api.py`

**Issue:**
- `config.yaml` advertises `soft_delete` feature (line 5)
- Code prepares for it: `task_service.py` lines 36-38 add `deleted: False` when flag enabled
- But soft-delete filtering is never implemented in storage/api

**Expected Outcome:**
Implement soft delete by:
1. Ensure tasks marked with `deleted: False` are created when feature enabled
2. Filter out deleted tasks from list endpoints
3. Add endpoint or logic to permanently delete vs soft delete
4. Add tests verifying soft-deleted tasks don't appear in lists

**Why it's good for newcomers:**
- Builds on existing infrastructure
- Medium complexity - good learning task
- Clear acceptance criteria
- Extends existing features

---

### 17. Improve Search Functionality
**Difficulty:** Medium | **Scope:** Feature enhancement  
**Files:** `src/services/task_service.py`, `src/api.py`

**Issue:**
- Search endpoint claims to do "fuzzy search" but only does substring matching
- Search ignores `userId` parameter
- No test for searching within a specific user's tasks

**Expected Outcome:**
Enhance search to:
1. Support fuzzy matching (e.g., using fuzzy-match library)
2. Filter by userId when provided
3. Search in title AND description (if added)
4. Add tests for multi-user search scenarios

**Why it's good for newcomers:**
- Improves API functionality
- Clear feature requirements
- Good introduction to search libraries
- Teaches user-scoped data filtering

---

## 📋 Summary by Difficulty

| Difficulty | Count | Tasks |
|-----------|-------|-------|
| Trivial   | 3     | Port mismatch, Unused variables (2x) |
| Easy      | 8     | Config bugs, Pagination, Toggle logic, User lookup, Docs, Comments, Cleanup, Tests |
| Medium    | 2     | Field consolidation, Soft delete, Search enhancement |

## 🎯 Recommended Start Points

**For first-timer unfamiliar with the codebase:**
1. Start with Task #1 (Port mismatch) - touches docs/config only
2. Move to Task #9-10 (Remove unused variables) - trivial, safe
3. Try Task #4 (Pagination fix) - isolated logic change with test coverage

**For someone comfortable with Python:**
1. Start with Task #6 (User lookup fix) - single line, big impact
2. Move to Task #5 (Toggle bug) - logic fix with existing test
3. Try Task #11 (Field consolidation) - refactoring practice

**For testing-focused contributors:**
1. Task #12-15 (Test improvements) - improve quality and coverage
2. Task #14 (User service tests) - new test writing
3. Task #13 (Due date parsing) - expand existing tests

---

## 📚 Resources

- **Testing:** See existing tests in `tests/` directory for patterns
- **Configuration:** Review `config.py` and `src/services/` for how settings are used
- **Storage:** `src/storage.py` contains all data persistence logic
- **API Endpoints:** `src/api.py` defines all REST endpoints

---

## ✨ How to Contribute

1. Choose a task that matches your interest and skill level
2. Create a branch: `git checkout -b fix/task-name`
3. Make your changes following the codebase style
4. Run existing tests: `pytest`
5. Submit a pull request with a description of changes
6. Respond to review feedback

**Thank you for contributing to Tasky! 🚀**
