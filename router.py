import hashlib

NUM_WORKERS = 3


def get_worker_id(user_id: str, event_type: str) -> int:
    """
    Determines which worker process should handle this notification.

    CURRENT BROKEN LOGIC:
    Routes based on event type. "CREATED" goes to Worker 0, "UPDATED" goes to Worker 1.
    This splits a user's events across different workers, destroying ordering.

    Requirements:
    - Route events for a specific user_id consistently to the same worker_id.
    - Keep load relatively balanced across workers 0, 1, and 2.
    """
    # 🚨 BROKEN CODE: Routes based on event type.
    # "CREATED" goes to Worker 0, "UPDATED" goes to Worker 1, others to 2.
    if event_type == "CREATED":
        return 0
    elif event_type == "UPDATED":
        return 1
    else:
        return 2

    # TODO: Implement Per-User FIFO routing logic.
    # Hint: Use a hashing algorithm (like md5) on the user_id, convert it to an
    # integer, and modulo by NUM_WORKERS to get a consistent worker ID.
