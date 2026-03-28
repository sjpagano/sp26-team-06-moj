# Individual Security Audit — Aidan Tison

## Finding
- **Bandit ID:** B105
- **Severity / Confidence:** Low/Medium
- **File and Line:** appl/__init__.py:16:15
- **What bandit detected:** A hardcoded secret key (`SECRET_KEY`) is embedded directly in the source code.

## OWASP Traceability
- **OWASP Category:** A02:2021 – Cryptographic Failures
- **Why this category:** This finding represents improper management of cryptographic elements within the source code. The `SECRET_KEY` is used by Flask to sign session data and protect application integrity, but
hardcoding it in the source code makes it easily discoverable as we discussed in class through things like source leaks, repository access, and output logs. Which completely removes the effectiveness of cryptographic 
protections and aligns with OWASP’s definition of cryptographic failures.

## Attacker Goal
- **What could an attacker do with this?** If an attacker obtains the `SECRET_KEY` by accessing the repository, leaked code, or another manner, they could forge session cookies and impersonate other users. For example, an attacker
could make a request with a forged session cookie to gain unauthorized access to protected endpoints, which could allow them to bypass authentication and potentially access or manipulate user data.

## Proposed Fix
- **What code change would address this?**

**Before:** 
  
`app.config['SECRET_KEY'] = 'dev-secret-key'`
  
**After:**  
  
`import os`  
`app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY')` 

- **What is the tradeoff?**

This fix requires setting environment variables in the development and deployment environment, which adds setup complexity. However, it significantly improves security by keeping secrets out of the codebase.

## Reflection
- **Is this finding a real risk for MoJ, or a false positive?**

This is a real risk, even though the severity is marked as low. If MoJ were deployed publicly or the repository were exposed, an attacker could use the hardcoded `SECRET_KEY` to compromise session security. While it "may" be
acceptable in a local dev. environment like school, it is not safe for production at all. Given that the MoJ involves user authentication and session handling, protecting the `SECRET_KEY` is essential to maintaining user 
security and application integrity.
