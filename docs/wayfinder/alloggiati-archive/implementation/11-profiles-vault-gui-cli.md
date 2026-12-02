# 11 - Implement profiles, vault fallback, GUI and CLI

Type: task
Status: planned
Blocked by: 06, 07, 08, 09, 10

## Scope

Implement multiple structure profiles, apartment associations, OS-keychain secret storage, passphrase-encrypted fallback, transient matrix prompts, local GUI flows and CLI commands over the shared services.

## Acceptance

- structure credentials and archives are isolated;
- password/WSKEY never appear in logs or normal output;
- matrix positions are entered interactively and discarded;
- GUI and CLI can authenticate, list available dates, start a download and show job status;
- browser history navigation is not required for supported operations;
- automated tests use fake keychain/vault providers and synthetic data.
