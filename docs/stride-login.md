# STRIDE Analysis: POST /login


| Threat | Attack Scenario | Current Mitigation | Gap? | OWASP Category |
|--------|----------------|-------------------|------|----------------|
| **S** — Spoofing | Attacker attempts to log in as another user using guessed or stolen credentials (e.g., brute force or credential stuffing). | Username/password authentication using hashed passwords (check_password). | No MFA, no rate limiting, no account lockout/backoff, no credential-stuffing defense. | A07 |
| **T** — Tampering | Attacker modifies the login request payload (e.g., injects malicious input or alters fields in JSON request). | Uses ORM (SQLAlchemy) which helps prevent SQL injection; basic JSON parsing. | No visible HTTPS/HSTS enforcement, no CSRF protection shown, no session fixation defense visible, secure cookie settings not shown. | A02 |
| **R** — Repudiation | User denies making a login attempt or attacker performs actions without traceability. | Minimal implicit logging (Flask default logs, if any). | No audit logging for successful/failed logins, no timestamped auth trail, no monitoring. | A09 |
| **I** — Info Disclosure | Sensitive data (credentials, session info) exposed via insecure transport or verbose error messages. | Generic error message ("Invalid credentials") avoids leaking which field failed. | No transport security shown; if TLS/cookie settings are weak, credentials or session data could leak. | A02 |
| **D** — Denial of Service | Attacker floods /login with repeated requests to exhaust resources or brute-force credentials. | None implemented at application level. | No rate limiting, no IP throttling, no CAPTCHA, no progressive delay, no lockout. | A04 |
| **E** — Elevation of Privilege | Attacker logs in as a normal user and attempts to gain admin privileges or hijack a session. | Role-based checks exist in other routes (e.g., admin route checks current_user.role). | No MFA/step-up auth for privileged accounts, no session regeneration shown, and privilege protection depends on downstream route checks. | A01 |
