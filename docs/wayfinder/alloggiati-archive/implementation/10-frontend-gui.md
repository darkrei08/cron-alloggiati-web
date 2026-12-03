# 10 - Implement the local GUI

Type: task
Status: in_progress
Blocked by: 07 ready at master commit 6d492d6; 08 ready at backend commit bcde95e
Repository: cron-alloggiati-web-frontend

## Scope

Create a separate Vue/TypeScript GUI consuming the pinned backend contract. Cover structure profiles, apartment selection, date-range validation, job launch/status, archive search, ZIP export request and backup status. BrowserOS Neo is for manual authenticated validation only and never a runtime dependency.

## Acceptance

- GUI renders against a local backend with synthetic fixtures;
- GUI rejects dates outside the 30-day contract before submission;
- credentials and session tokens are never displayed or stored by the frontend;
- loading, empty, error and retry states exist for job and archive views;
- keyboard navigation and basic accessibility checks pass;
- no portal credentials or real receipt screenshots enter the repo.
