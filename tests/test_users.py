def test_create_user_and_list(client):
    r = client.post("/users", json={"name": "Ada", "email": "ada@example.com"})
    assert r.status_code == 200

    r2 = client.get("/users")
    assert r2.status_code == 200
    data = r2.get_json()
    assert data["count"] == 1
    assert data["items"][0]["name"] == "Ada"


def test_user_query_filter(client):
    client.post("/users", json={"name": "Alice"})
    client.post("/users", json={"name": "Bob"})

    r = client.get("/users", params={"q": "ali"})
    assert r.status_code == 200
    assert r.get_json()["count"] == 1
