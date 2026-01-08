# New Contributor Tasks for Tasky API

This document outlines beginner-friendly improvement opportunities for the Tasky API project. These tasks are designed to be low-complexity, well-scoped, and safe for first-time contributors while providing meaningful value to the project.

## Documentation Tasks

### 1. Fix README Port Inconsistency
**Difficulty:** Very Easy
**Files:** `README.md`, `config.yaml`
**Description:** The README mentions port 8000 in the quickstart, but `config.yaml` shows port 5000. Update the README to match the actual default port.
**Expected Outcome:** Consistent port documentation across files.

### 2. Add Missing API Documentation
**Difficulty:** Easy
**Files:** `README.md`
**Description:** The README lists endpoints but lacks request/response examples. Add simple JSON examples for each endpoint.
**Expected Outcome:** Clearer API documentation for developers.

### 3. Document Environment Variables
**Difficulty:** Easy
**Files:** `README.md`
**Description:** Create a section listing all environment variables (AUTH_DISABLED, PERSIST, etc.) with descriptions.
**Expected Outcome:** Complete configuration reference.

## Code Quality Tasks

### 4. Add Type Hints to Utility Functions
**Difficulty:** Easy
**Files:** `src/utils.py`
**Description:** Add proper type hints to the functions in `utils.py` (new_id, parse_due, now_iso).
**Expected Outcome:** Better code documentation and IDE support.

### 5. Improve Error Messages
**Difficulty:** Easy
**Files:** `src/api.py`
**Description:** Replace generic error messages with more descriptive ones (e.g., "userId required" → "userId is required in request body").
**Expected Outcome:** Better developer experience when using the API.

### 6. Add Docstrings to Service Methods
**Difficulty:** Easy
**Files:** `src/services/task_service.py`, `src/services/userService.py`
**Description:** Add docstrings to all public methods in the service classes explaining what they do and their parameters.
**Expected Outcome:** Self-documenting code.

## Testing Tasks

### 7. Add Basic Health Check Test
**Difficulty:** Easy
**Files:** `tests/test_health.py` (new file)
**Description:** Create a test file that tests the root endpoint ("/") returns the expected status response.
**Expected Outcome:** Coverage for the health check endpoint.

### 8. Test Edge Cases in Task Creation
**Difficulty:** Easy
**Files:** `tests/test_tasks.py`
**Description:** Add tests for task creation with minimum title length (currently auto-appends "!!!" for short titles).
**Expected Outcome:** Better test coverage for validation logic.

### 9. Add User Search Test
**Difficulty:** Easy
**Files:** `tests/test_users.py`
**Description:** Add a test that verifies the user search functionality works with partial name matches.
**Expected Outcome:** Test coverage for the user filtering feature.

## Bug Fixes

### 10. Fix Pagination Off-by-One Error
**Difficulty:** Medium
**Files:** `src/api.py`
**Description:** The pagination logic has an off-by-one error in calculating the start index. Fix the calculation in the `list_tasks` endpoint.
**Expected Outcome:** Correct pagination behavior.

### 11. Fix User Existence Check Bug
**Difficulty:** Medium
**Files:** `src/services/userService.py`, `src/storage.py`
**Description:** The `exists` method checks by name instead of ID. Update it to properly check by user ID.
**Expected Outcome:** Correct user validation in task creation.

### 12. Standardize Date Format in Task Completion
**Difficulty:** Easy
**Files:** `src/services/task_service.py`
**Description:** The `updated_at` field uses different formats in different places. Ensure consistent ISO format.
**Expected Outcome:** Consistent timestamp formatting.

## Feature Enhancements

### 13. Implement Soft Delete Flag
**Difficulty:** Medium
**Files:** `src/services/task_service.py`, `src/storage.py`
**Description:** The soft delete feature is mentioned in config but not implemented. Add the `deleted` field handling.
**Expected Outcome:** Tasks can be marked as deleted instead of removed.

### 14. Add Task Priority Validation
**Difficulty:** Easy
**Files:** `src/services/task_service.py`
**Description:** Currently priority accepts any value. Add validation to ensure it's an integer between 1-5.
**Expected Outcome:** Consistent priority values.

### 15. Add Basic Input Validation
**Difficulty:** Easy
**Files:** `src/api.py`
**Description:** Add basic validation for required fields in POST endpoints using Flask's request validation.
**Expected Outcome:** Better error handling for malformed requests.

## Configuration Tasks

### 16. Unify Configuration Loading
**Difficulty:** Medium
**Files:** `src/config.py`, `config.yaml`
**Description:** The config loads from environment variables but also has a YAML file. Consider using the YAML file as the single source of truth.
**Expected Outcome:** Simplified configuration management.

### 17. Add Default Values Documentation
**Difficulty:** Easy
**Files:** `src/config.py`
**Description:** Add comments in `config.py` explaining what each default value does and valid ranges.
**Expected Outcome:** Self-documenting configuration.

## Getting Started

1. Choose a task that interests you
2. Read the relevant code files to understand the current implementation
3. Make your changes following the existing code style
4. Run the tests: `pytest`
5. Test your changes manually using the API
6. Submit a pull request with a clear description of what you changed

Remember: These tasks are designed to be small and focused. If you have questions, don't hesitate to ask in your pull request or issue comments!</content>
<parameter name="filePath">c:\Users\v-quansenwen\work\community\first-issue-0108\grok-fast\NEW_CONTRIBUTOR_TASKS.md