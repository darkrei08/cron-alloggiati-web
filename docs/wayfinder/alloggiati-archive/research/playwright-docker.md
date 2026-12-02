# Research: playwright-docker

Official Playwright documentation:

- **Docker security and browser automation:** Playwright’s Docker image is intended for testing/development, not untrusted websites. For scraping or crawling, run as a non-root user and use a seccomp profile; `--ipc=host` and `--init` are recommended. ([playwright.dev](https://playwright.dev/docs/docker?utm_source=openai))
- **Persistent browser context:** `launchPersistentContext(userDataDir)` stores cookies and local storage on disk. Use a dedicated automation profile—Playwright warns against using your normal Chrome profile—and do not launch multiple instances with the same directory. ([playwright.dev](https://playwright.dev/docs/api/class-browsertype?utm_source=openai))
- **Authentication persistence:** Prefer `storageState` for reusable cookies, local storage, IndexedDB, and WebAuthn state. Store auth files in `playwright/.auth`, add them to `.gitignore`, and never commit them because they may contain impersonation-capable credentials. ([playwright.dev](https://playwright.dev/docs/auth?utm_source=openai))
- **HTTP credentials:** `httpCredentials` supports username/password authentication, optionally restricted to a specific origin and configured to send credentials always or only after a `401` response. ([playwright.dev](https://playwright.dev/docs/api/class-browsertype?utm_source=openai))
- **WebAuthn/passkey credentials:** Playwright provides a virtual authenticator through `context.credentials`; stored passkeys include private keys, so protect storage-state files accordingly. ([playwright.dev](https://playwright.dev/docs/api/class-credentials?utm_source=openai))

### Sources

- [Playwright Docker](https://playwright.dev/docs/docker)
- [BrowserType API — `launchPersistentContext`](https://playwright.dev/docs/api/class-browsertype)
- [Playwright Authentication](https://playwright.dev/docs/auth)
- [BrowserContext API — `storageState`](https://playwright.dev/docs/api/class-browsercontext)
- [Credentials API](https://playwright.dev/docs/api/class-credentials)
