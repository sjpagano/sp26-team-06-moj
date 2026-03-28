# Individual Security Audit — Prakruti Patel

## Finding

* **Bandit ID:** B105 (hardcoded_password_string)
* **Severity / Confidence:** Low / Medium
* **File and Line:** app/**init**.py:16
* **What bandit detected:** A hardcoded secret key (`'dev-secret-key'`) is stored directly in the application source code.

## OWASP Traceability

* **OWASP Category:** A02:2021 Cryptographic Failures
* **Why this category:**
  Flask uses the SECRET_KEY to cryptographically sign session cookies, ensuring they cannot be modified by clients. Hardcoding this key exposes sensitive cryptographic material and violates secure key management practices. OWASP A02 includes failures where secrets are improperly stored or exposed, making this a direct match.

## Attacker Goal

* **What could an attacker do with this?**
  If an attacker gains access to the source code (for example, through a public repository or leak), they could use the SECRET_KEY to forge valid session cookies. This would allow them to impersonate users or escalate privileges. For example, an attacker could craft a session cookie that appears to belong to an admin user and send it with a request to gain unauthorized access to protected routes.

## Proposed Fix

* **What code change would address this?**

  **Before:**

  ```python
  app.config['SECRET_KEY'] = 'dev-secret-key'
  ```

  **After:**

  ```python
  import os
  app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY')
  ```

  Additionally, set a secure key in the environment:

  ```
  export SECRET_KEY="strong-random-value"
  ```

* **What is the tradeoff?**
  This introduces additional configuration during deployment, but significantly improves security by preventing sensitive data from being exposed in the source code.

## Reflection

* **Is this finding a real risk for MoJ, or a false positive?**
  This is a real risk if the application is deployed beyond a local development environment. MoJ includes authentication features, so protecting session integrity is important. If the secret key is exposed, attackers could compromise user sessions. While the current risk may be lower in a local setup, it is still important to fix to prevent insecure deployment practices.
