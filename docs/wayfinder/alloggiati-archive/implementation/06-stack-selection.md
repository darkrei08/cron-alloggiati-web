# 06 - Select the application stack

Type: grilling
Status: open
Blocked by:

## Question

Choose the smallest maintainable stack that supports one shared application core for a local GUI, CLI, worker, scheduler, PostgreSQL, Redis and Docker Compose. Compare Laravel monolith + Livewire/Blade + Artisan, Laravel API + SPA, Next.js/Node, and Python FastAPI/Vue/Typer. The decision must cover SOAP/WSKEY integration, OS keychain access, queue/scheduler support, local Docker UX, testing, AGPL-compatible dependencies and future native packaging.

## Acceptance

- one stack selected;
- rationale recorded in `spec.md`;
- rejected alternatives and their trade-offs recorded;
- exact initial runtime versions and validation commands recorded;
- no implementation starts before this ticket is resolved.
