# Support / Helpdesk Logging Requirements

## 1. Event: Failed Login Attempt
- **Fields**:
  - Timestamp
  - Username or email
  - Source IP
  - Reason for failure (wrong password, account locked, etc.)
  - Browser or device info (optional, if available)
- **Level**: WARNING
- **Risk if absent**: Without logging failed login attempts, the support team won’t be able to identify when a user has trouble accessing their account. 
If a user reaches out with an issue and no logs are available, it will be hard to troubleshoot or detect brute force attempts.

## 2. Event: User Session Expiry or Logout
- **Fields**:
  - Timestamp
  - Username or email
  - Session ID or token
  - Reason for session expiration (timeout, user action, system shutdown)
- **Level**: INFO
- **Risk if absent**: If session expirations aren’t logged, the support team won’t know when or why a user’s session ends unexpectedly. This could result
in unresolved user complaints about losing access or having to log in repeatedly.

## 3. Event: Password Reset Request
- **Fields**:
  - Timestamp
  - Username or email
  - Source IP
  - Method (email, SMS, security question)
  - Result (success, failure)
- **Level**: INFO
- **Risk if absent**: Missing logs for password reset requests make it harder to track if a user’s reset request was legitimate. If the user didn’t request
the reset, the support team won’t know and could miss a potential security incident.

## 4. Event: Account Locked Due to Multiple Failed Login Attempts
- **Fields**:
  - Timestamp
  - Username or email
  - Number of failed attempts
  - Source IP
  - Reason for lockout (e.g., too many attempts, account suspected of being compromised)
- **Level**: WARNING
- **Risk if absent**: Without logs for account lockouts, the support team will have no idea why a user’s account is inaccessible. Users may reach out about
being locked out, and without these logs, the team won't know if it’s due to failed login attempts or other factors.

## 5. Event: User Account Created
- **Fields**:
  - Timestamp
  - Username or email
  - Registration source (self-registration, admin-created)
  - Result (success, failure)
- **Level**: INFO
- **Risk if absent**: If account creation isn’t logged, support will have no way of verifying when a user was added or if there was an issue during the
registration process. This is especially important if users are having trouble with sign-up or need help with their account.

## 6. Event: User Request to Update Profile Information
- **Fields**:
  - Timestamp
  - Username or email
  - Fields updated (email, password, etc.)
  - Who made the change (user or admin)
  - Result (success, failure)
- **Level**: INFO
- **Risk if absent**: If profile updates aren’t logged, users who contact support with issues about their account changes may not have a clear record
of what was updated or why. This is crucial when dealing with disputes over changes or lost data.

## 7. Event: Failed API Request (e.g., joke submission or retrieval)
- **Fields**:
  - Timestamp
  - Endpoint (e.g., /jokes)
  - User or client ID (if available)
  - Error message (e.g., "500 Internal Server Error")
  - Payload or request details (e.g., invalid data sent)
- **Level**: ERROR
- **Risk if absent**: Not logging failed API requests means the support team won’t know when the backend fails to process a user’s action (like submitting
a joke or retrieving jokes). This makes it harder to diagnose and fix issues users are encountering.

## 8. Event: Admin Action (e.g., delete user, ban, etc.)
- **Fields**:
  - Timestamp
  - Admin username or ID
  - Action performed (e.g., delete user, suspend account, etc.)
  - Affected user’s ID or username
  - Reason for the action (optional, e.g., user violating terms)
- **Level**: INFO
- **Risk if absent**: If admin actions are not logged, there’s no way to track what happened if users contact support about account suspensions, deletions,
or bans. Missing logs could lead to misunderstandings or missed opportunities to resolve user issues.

## Log Level Summary
- **INFO**: General operational logs that track user interactions and account actions (e.g., logins, password resets, profile updates).
- **WARNING**: Something went wrong, but not critical (e.g., failed logins, session timeouts).
- **ERROR**: Critical issues that affect system functionality (e.g., failed API requests, database errors).

## General Risks
- Without logging these events, your support team will have very little visibility into what happened during user interactions. When users reach out with issues, 
the support team might not be able to quickly determine whether the problem is user error, a system failure, or something else.
- **Slow resolution**: Missing logs can delay troubleshooting and make it harder for the support team to provide timely responses to users, impacting the user experience.

---

### Note:
- **AI Tools Used**: ChatGPT was used for formatting and generating examples in line with the required logging specifications.
