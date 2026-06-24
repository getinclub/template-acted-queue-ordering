# Ticket NOTIF-404: Fix Notification Queue Ordering

## The Scenario

You are scaling the user onboarding notification system. To handle high traffic, we increased our processing queue to **3 concurrent worker processes**. 

Immediately, users began complaining about a strange UX bug:
*   They receive their `"Passed / Success"` notifications on their pull request *before* the `"Welcome / Started"` messages, even though the backend dispatches them in the correct sequential order.

## The Root Cause

Because the system handles notifications in parallel across multiple workers, worker execution times vary. Under the current router logic, events of different types (e.g. `CREATED` vs `UPDATED`) for the *same user* are routed to different workers. Worker 2 finishes processing the update event before Worker 1 finishes the creation event.

Strict global FIFO (First-In-First-Out) is impossible without sacrificing horizontal scale. Instead, we must guarantee **Per-User FIFO**. All notification events for any single user must always go to the **same worker process**, so that they are processed sequentially in the order they arrived.

## Your Task

Open `router.py` and modify `get_worker_id(user_id: str, event_type: str) -> int`.
1.  Ensure all events for a given `user_id` are consistently routed to the **same worker ID** (an integer between `0` and `2` inclusive).
2.  Do not route based on the `event_type`.
3.  Ensure the events are distributed relatively evenly across workers (don't route everyone to worker `0`). Use a consistent hashing function like `hashlib.md5` or the built-in `hash` modulo `NUM_WORKERS`.

## How to Test

1. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
2. Run tests:
   ```bash
   pytest
   ```
