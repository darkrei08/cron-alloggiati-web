# 10 - Implement jobs, scheduler and Redis boundary

Type: task
Status: planned
Blocked by: 06, 07, 08, 09

## Scope

Implement the shared job engine used by GUI and CLI: date enumeration, idempotency, bounded retry/backoff, resume, permanent failure, audit state and GUI-configurable local scheduling. Redis handles only sessions/realtime; PostgreSQL remains authoritative.

## Acceptance

- interrupted jobs resume without duplicate canonical artifacts;
- transient and permanent failures are distinguishable;
- retry limits and backoff are bounded and tested;
- scheduler configuration is persisted without secrets;
- Redis outage does not destroy job history or audit state;
- CLI and GUI invoke the same job service.
