# Individual Security Audit — Pratik Patel

## Finding
- **Bandit ID:** B105 hardcoded_password_string
- **Severity / Confidence:** Low / Medium
- **File and Line:** app/__init__.py:16
- **What bandit detected:** A hardcoded secret value used as the Flask SECRET_KEY, which is treated like a password because it protects session cookies.

## OWASP Traceability
- **OWASP Category:** A02:2021 Cryptographic Failures
- **Why this category:** Flask uses SECRET_KEY to sign session cookies so clients cannot forge or tamper with authentication state. If the signing key is predictable or shared publicly, the protection provided by cryptography is effectively weakened, which matches the idea of cryptographic failures caused by poor key management. Even though the app is an MVP, this is still a real security control used for authentication sessions.

## Attacker Goal
- **What could an attacker do with this?** If the app were deployed publicly with the hardcoded SECRET_KEY, an attacker who learns the key could potentially forge or modify signed session cookies. In practice, that could let them pretend to be another user or escalate privileges if the session cookie contains authentication or role information. The attacker’s goal would be to bypass authentication and become “logged in” or “admin” without knowing a real password.

## Proposed Fix
- **What code change would address this?** Replace the hardcoded SECRET_KEY with an environment-based configuration so the secret is not stored in source control.

  **Before (current):**
  ```python
  app.config['SECRET_KEY'] = 'dev-secret-key'

  **After (proposed):**
  ```python
  import os
  app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key')

  ```markdown
  - **What is the tradeoff?** This adds a deployment/config requirement to set SECRET_KEY in the environment for real deployments, but it prevents accidentally shipping a known signing key.

  ## Reflection
  - **Is this finding a real risk for MoJ, or a false positive?** It is low risk for a purely local MVP, but becomes a real risk once MoJ is deployed publicly because SECRET_KEY protects session integrity for login. The fix is low effort and reduces the chance of an insecure deployment later.
