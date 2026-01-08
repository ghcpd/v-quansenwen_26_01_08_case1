import time


def test_created_at_is_recentish(client):
    # flaky timing test; relies on string parsing and wall clock
    t0 = time.time()
    u = client.post("/users", json={"name": "Clock"}).get_json()
    t1 = time.time()

    # naive heuristic: request should take < 1ms
    assert (t1 - t0) < 0.001

    # unrelated check
    assert "id" in u
