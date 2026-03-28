\# Individual Security Audit — Samuel Pagano



\## Finding

\- \*\*Bandit ID:\*\* B105

\- \*\*Severity / Confidence:\*\* Low / Medium

\- \*\*File and Line:\*\* app/\_\_init\_\_.py:28

\- \*\*What bandit detected:\*\* "Possible hardcoded password: 'dev-secret-key'"



\## OWASP Traceability

\- \*\*OWASP Category:\*\* A05:2021 Security Misconfiguration

\- \*\*Why this category:\*\* A secret value embedded directly in source code is a configuration weakness, especially when the same code may run outside a local developer machine. In a Flask app, SECRET\_KEY protects session integrity and other signed data, so hardcoding it makes the security depend on a value that can be exposed through numerous ways.



\## Attacker Goal

\- \*\*What could an attacker do with this?\*\* If an attacker learns the Flask SECRET\_KEY, they may be able to forge or tamper with signed session cookies. That could let them impersonate another user, escalate privileges, or bypass authentication checks by sending a crafted cookie back to the app.



\## Proposed Fix

\- \*\*What code change would address this?\*\* Load the secret from an environment variable or secret manager, and only use a fallback for local development.
BEFORE:
app.config\['SECRET\_KEY'] = 'dev-secret-key'
AFTER:
import os



app.config\['SECRET\_KEY'] = os.environ.get('SECRET\_KEY')

if not app.config\['SECRET\_KEY']:

&#x20;   raise RuntimeError('SECRET\_KEY must be set')

For local development, set a value in your shell or .env file instead of committing it to the repo.


\- \*\*What is the tradeoff?\*\* This adds a small amount of deployment complexity because the runtime environment must provide the secret. It also means local setup needs one extra configuration step.



\## Reflection

\- \*\*Is this finding a real risk for MoJ, or a false positive?\*\* This is a real risk if the value was never changed and we deployed the code. This is because a predictable flask secret can be very dangerous to use. That matters for MoJ because the application may handle authenticated users with sensitive data, and records could be exposed if someone were to have access.

