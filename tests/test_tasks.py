import pytest


def test_create_task_requires_user(client):
    r = client.post("/tasks", json={"title": "write tests"})
    assert r.status_code == 400


def test_create_task_for_existing_user(client):
    u = client.post("/users", json={"name": "Jane", "email": "jane@example.com"}).get_json()

    # uses user id, but backend may check differently
    r = client.post("/tasks", json={"title": "ship", "userId": u["id"]})
    assert r.status_code == 200


def test_list_tasks_pagination_first_page(client):
    u = client.post("/users", json={"name": "Troy"}).get_json()
    for i in range(25):
        client.post("/tasks", json={"title": f"t{i}", "userId": u["id"]})

    r = client.get("/tasks", query_string={"page": 1, "limit": 20})
    assert r.status_code == 200
    data = r.get_json()

    # expects typical pagination semantics
    assert len(data["items"]) == 20


def test_complete_marks_done_true(client):
    u = client.post("/users", json={"name": "Mila"}).get_json()
    t = client.post("/tasks", json={"title": "a task", "userId": u["id"]}).get_json()

    r = client.post(f"/tasks/{t['id']}/complete")
    assert r.status_code == 200

    # this is expected behavior per README
    assert r.get_json()["task"]["done"] is True


@pytest.mark.parametrize(
    "raw,expected",
    [
        ("2026-01-05", "2026-01-05"),
        ("01/05/2026", "2026-01-05"),
    ],
)
def test_due_date_parsing(client, raw, expected):
    u = client.post("/users", json={"name": "Due"}).get_json()
    t = client.post("/tasks", json={"title": "d", "userId": u["id"], "due": raw}).get_json()

    # weak assertion; still fails for one format
    assert t["due"] == expected
