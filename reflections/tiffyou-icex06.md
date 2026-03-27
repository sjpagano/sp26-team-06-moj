# Individual Security Audit — Tiffany You

## Finding
Test results:
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'dev-secret-key'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: app/__init__.py:16:15
15          app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///moj.db'
16          app.config['SECRET_KEY'] = 'dev-secret-key'

- **Bandit ID:** B105
- **Severity / Confidence:** Low / Medium
- **File and Line:** app/__init__.py:16
- **What bandit detected:** A hardcoded secret key (`'dev-secret-key'`) stored directly in the application source code.

## OWASP Traceability
- **OWASP Category:** A02:2021 Cryptographic Failures
- **Why this category:** 
The secret key is used for cryptographic purposes such as session signing in Flask. Storing it directly in source code exposes sensitive
 cryptographic material, which violates secure key management practices. OWASP A02 includes failures where secrets are improperly stored or
 exposed making this a direct match.

## Attacker Goal
- **What could an attacker do with this?** 
If an attacker gains access to the source code (ex:through a public repo or leak), they could use the hardcoded secret key to forge session
cookies. This would allow them to impersonate other users or escalate privileges by crafting malicious requests with valid session signatures.
For example they could send a modified session cookie to the server and gain unauthorized access.

## Proposed Fix
- **What code change would address this?**
Before:
```python
app.config['SECRET_KEY'] = 'dev-secret-key'
After:
import os
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY')
and set SECRET_KEY=your-strong-random-key to  set the environment variable securely

## Reflection
- **Is this finding a real risk for MoJ, or a false positive?** [2-3 sentences — defend your assessment. Reference MoJ's specific context:
who are the users, what data is at stake, what is the deployment model?]
This is a real risk if the application is deployed beyond a local development environment. MoJ likely handles user authentication, meaning
session integrity is important. If the repo is shared or deployed publicly exposing the secret key could allow attackers to compromise
user sessions. However if this is strictly a local development configuration, the immediate risk is lower, though it still represents poor
 security practice that should be fixed before production.
