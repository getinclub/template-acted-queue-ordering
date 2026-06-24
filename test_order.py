from router import NUM_WORKERS, get_worker_id


def test_user_events_route_to_same_worker():
    # For a single user, different event types MUST map to the same worker
    user_id = "user_alice_123"
    worker_created = get_worker_id(user_id, "CREATED")
    worker_updated = get_worker_id(user_id, "UPDATED")
    worker_deleted = get_worker_id(user_id, "DELETED")

    assert (
        worker_created == worker_updated
    ), f"Expected same worker, got {worker_created} and {worker_updated}"
    assert (
        worker_updated == worker_deleted
    ), f"Expected same worker, got {worker_updated} and {worker_deleted}"


def test_worker_id_is_valid_range():
    # Worker IDs must be valid integers in range [0, NUM_WORKERS - 1]
    for i in range(100):
        user_id = f"user_{i}"
        for event in ["CREATED", "UPDATED", "DELETED"]:
            wid = get_worker_id(user_id, event)
            assert isinstance(wid, int), "Worker ID must be an integer"
            assert (
                0 <= wid < NUM_WORKERS
            ), f"Worker ID {wid} is out of bounds (must be 0, 1, or 2)"


def test_distribution_is_balanced():
    # Asserts that traffic is balanced. 
    # If the user routes everyone to worker 0, same-worker passes but distribution fails.
    counts = {0: 0, 1: 0, 2: 0}
    for i in range(300):
        user_id = f"user_scale_test_{i}"
        wid = get_worker_id(user_id, "CREATED")
        if wid in counts:
            counts[wid] += 1

    total = sum(counts.values())
    assert total == 300
    for wid, count in counts.items():
        percent = (count / total) * 100
        assert (
            percent > 15
        ), f"Worker {wid} only received {percent:.1f}% of the traffic. Poor distribution!"

    delta = max(counts.values()) - min(counts.values())
    assert delta < 100, f"Load distribution is too skewed (difference of {delta} between workers)"
