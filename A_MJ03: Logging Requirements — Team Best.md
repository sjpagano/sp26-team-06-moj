# A_MJ03 - Logging Requirements (Team Best)
## Date: 2026/03/30

## Section 1 - Individual Summaries

### Client/User - @aidtison (Aidan)
&emsp;The Client/User dimension focuses on logging events that directly impact the user experience, transparency, and accountability of actions taken within MoJ. 
Key events include successful login, joke submission, and failed user actions (permission denied), each capturing fields such as timestamps, user IDs, 
and action details. These logs should support user-facing needs such as tracking account activity, resolving disputes (“what happened to my joke?”), and providing a clear audit 
trail of user interactions with the system.

#### Recommended Log Events:  
#### 1. User Login (Successful)
**Fields:** `timestamp`, `user_id`, `username`, `source_ip`, `device/browser_info`  
**Level:** INFO  
**Why:** Provides users with a visible record of account access and helps identify unauthorized logins  

#### 2. Joke Submission
**Fields:** `timestamp`, `user_id`, `joke_id`, `joke_text` (or hash), `submission_status`  
**Level:** INFO  
**Why:** Enables users to confirm their content was successfully submitted and stored  

#### 3. Failed User Action (Permission Denied)
**Fields:** `timestamp`, `user_id`, `attempted_action`, `resource_id`, `failure_reason`  
**Level:** WARNING  
**Why:** Helps users understand why an action failed (e.g., trying to delete another user’s joke) 

**Key Insight:** Logging directly impacts user trust and accountability by making system actions visible and verifiable.

-----

### Operational - @pp31 (Pratik)
&emsp;The Operational dimension emphasizes system reliability, performance monitoring, and deployment visibility. Key events include request lifecycle 
tracking (response time), database connection health checks, and migration application logs. These logs provide insight into system performance 
and ensure that issues like slow endpoints or failed deployments are detected early.  

#### Recommended Log Events:  

#### 1. Database Connection Health Check
**Fields:** `timestamp`, `check_type`, `connection_status`, `latency_ms`, `pool_size`, `active_connections`  
**Level:** WARNING (on failure), INFO (on success)  
**Why:** SQLAlchemy maintains a connection pool to SQLite. If the pool
is exhausted or the database file is locked, all write operations fail
silently. Logging connection health on each request cycle surfaces this
before users see 500 errors on POST /jokes or POST /register.

#### 2. Request Lifecycle — Response Time
**Fields:** `timestamp`, `request_id`, `endpoint`, `method`, `status_code`, `duration_ms`, `user_id`  
**Level:** INFO (under threshold), WARNING (over threshold)  
**Why:** Tracks how long each request takes end to end. If POST /jokes
starts averaging 800ms after a schema change, this log catches the
regression before users notice. Threshold should be configurable —
suggest 500ms for MVP.

#### 3. Config Override Applied
**Fields:** `timestamp`, `config_key`, `source`, `previous_value_type`, `new_value_type`, `new_value_type`  
**Level:** INFO  
**Why:** create_app() accepts a config dict that overrides defaults.
In testing this switches to sqlite:///:memory:. In production it sets
the real database URI. Logging which overrides were applied confirms
the app is running with the intended configuration and catches cases
where test config leaks into production.

**Key Insight:** Without operational logging, teams lose the ability to diagnose system failures and must debug without context.

-----

### Operational - @sjpagano (Sam)
&emsp;This Operational perspective focuses on runtime diagnostics and error visibility. Key events include API request received, unhandled exceptions, 
and database write failures. These logs capture request-level context and system errors, enabling developers to trace failures and diagnose issues 
quickly.  

#### Recommended Log Events:  

#### 1. API Request Received
**Fields:** `timestamp`, `request_id`, `endpoint`, `HTTP method`, `user_id` (if authenticated), `source_ip`, `user_agent`  
**Level:** INFO  
**Why:** Creates a baseline record of traffic across routes like /register, /login, /logout, /jokes, and /admin/users. This helps measure usage patterns and trace requests during incidents.

#### 2. Unhandled Exception in Route Handler
**Fields:** `timestamp`, `request_id`, `endpoint`, `exception_type`, `stack_trace`, `server_instance`   
**Level:** ERROR  
**Why:** Captures crashes or unexpected code paths in routes such as submit\_joke() or list\_users(). This gives developers the exact failure point for debugging.

#### 3. Slow Request Threshold Exceeded
**Fields:** `timestamp`, `request_id`, `endpoint`, `latency_ms`, `threshold_ms`, `server_instance`  
**Level:** WARNING  
**Why:** Flags performance degradation before users report a full outage. If /jokes or /login becomes slow, this log helps detect it early.

**Key Insight:** Effective logging requires capturing both expected activity and unexpected failures to fully understand system behavior.

-----

### Support/Helpdesk - @tiffyou (Tiffany)
&emsp;The Support dimension focuses on logs that help diagnose user issues and reconstruct user sessions. Key events include failed login attempts, 
password reset requests, and failed API requests. These logs allow support teams to answer questions like “why can’t I log in?” or “what happened 
to my request?”.  

#### Recommended Log Events:  

#### 1. Event: Admin Action (e.g., delete user, ban, etc.)
**Fields:** `timestamp`, `admin_id`, `action_performed`, `affected_user_id`, `reason`  
**Level:** INFO  
**Why:** If admin actions are not logged, there’s no way to track what happened if users contact support about account suspensions, deletions,
or bans. Missing logs could lead to misunderstandings or missed opportunities to resolve user issues.

#### 2. Event: Password Reset Request
**Fields:** `timestamp`, `username_or_email`, `source_ip`, `method`, `result`  
**Level:** INFO  
**Why:** Missing logs for password reset requests make it harder to track if a user’s reset request was legitimate. If the user didn’t request
the reset, the support team won’t know and could miss a potential security incident.

#### 3. Event: Failed API Request (e.g., joke submission or retrieval)
**Fields:** `timestamp`, `endpoint`, `user_id`, `error_message`, `request_details`  
**Level:** ERROR  
**Why:** Not logging failed API requests means the support team won’t know when the backend fails to process a user’s action (like submitting
a joke or retrieving jokes). This makes it harder to diagnose and fix issues users are encountering.

**Key Insight:** Logging serves as the primary tool for support teams to bridge the gap between user complaints and system behavior.

-----

### Regulatory/Compliance - @patelprr (Prakruti)
&emsp;The Regulatory dimension ensures accountability, auditability, and legal compliance. Key events include failed login attempts, data access tracking, 
and permission denied events. These logs provide an audit trail of user activity and system access, supporting investigations and ensuring data 
protection standards are met.  

#### Recommended Log Events:  

#### 1. Data Modification (Create/Edit/Delete Joke)
**Fields:** `timestamp`, `user_id`, `action_type`, `joke_id`  
**Level:** INFO  
**Why:** Ensures traceability of changes made to system data

#### 2. User Data Access
**Fields:** `timestamp`, `user_id`, `accessed_resource`, `action_type`  
**Level:** INFO  
**Why:** Important for compliance to track who accessed system data

#### 3. Multiple Failed Login Attempts (Threshold Exceeded)
**Fields:** `timestamp`, `username`, `attempt_count`, `source_ip`  
**Level:** CRITICAL  
**Why:** Indicates a potential attack and requires immediate attention

**Key Insight:** Logging is essential for preventing repudiation by ensuring all critical actions are traceable and verifiable.

-----


## Section 2 - Unified Logging Specification

| #  | Event                             | Fields                                                                  | Log Level                                           | Dimension(s)                | Priority |
| -- | --------------------------------- | ----------------------------------------------------------------------- | --------------------------------------------------- | --------------------------- | -------- |
| 1  | Failed login attempt              | `timestamp`, `username_attempted`, `source_ip`, `failure_reason`        | WARNING — indicates potential misuse or user error  | Regulatory, Support         | High     |
| 2  | Successful login                  | `timestamp`, `user_id`, `source_ip`, `session_id`                       | INFO — normal user activity tracking                | Client, Regulatory          | High     |
| 3  | User logout / session end         | `timestamp`, `user_id`, `session_id`, `reason`                          | INFO — session lifecycle tracking                   | Client, Support             | Medium   |
| 4  | Joke submission                   | `timestamp`, `user_id`, `joke_id`, `submission_status`                  | INFO — confirms user action completed               | Client                      | High     |
| 5  | Joke deletion                     | `timestamp`, `user_id`, `joke_id`, `deletion_reason`                    | INFO — maintains accountability for removed content | Client, Regulatory          | Medium   |
| 6  | Joke rating action                | `timestamp`, `user_id`, `joke_id`, `rating_value`                       | INFO — tracks user interaction                      | Client                      | Low      |
| 7  | Permission denied action          | `timestamp`, `user_id`, `attempted_action`, `resource`, `reason`        | WARNING — indicates unauthorized attempt            | Client, Regulatory, Support | High     |
| 8  | Profile update                    | `timestamp`, `user_id`, `fields_changed`, `change_status`               | INFO — tracks account changes                       | Client, Support             | Medium   |
| 9  | API request received              | `timestamp`, `request_id`, `endpoint`, `method`, `user_id`, `source_ip` | INFO — baseline request tracking                    | Operational                 | High     |
| 10 | Request lifecycle (response time) | `timestamp`, `request_id`, `endpoint`, `duration_ms`, `status_code`     | INFO/WARNING — performance monitoring               | Operational                 | High     |
| 11 | Unhandled exception               | `timestamp`, `request_id`, `endpoint`, `exception_type`, `stack_trace`  | ERROR — system failure requiring attention          | Operational                 | High     |
| 12 | Database write failure            | `timestamp`, `request_id`, `operation`, `model_name`, `error_message`   | ERROR — critical persistence issue                  | Operational                 | High     |
| 13 | Validation failure                | `timestamp`, `request_id`, `endpoint`, `field_name`, `reason`           | INFO — expected client-side error                   | Operational                 | Medium   |
| 14 | Database connection health check  | `timestamp`, `connection_status`, `latency_ms`, `active_connections`    | INFO/WARNING — system health monitoring             | Operational                 | High     |
| 15 | Migration applied                 | `timestamp`, `migration_id`, `status`, `duration_ms`                    | INFO — deployment tracking                          | Operational                 | Medium   |
| 16 | Account creation                  | `timestamp`, `user_id`, `source_ip`, `registration_method`              | INFO — audit and support tracking                   | Support, Regulatory         | High     |
| 17 | Password reset request            | `timestamp`, `user_id`, `source_ip`, `method`, `result`                 | INFO — account recovery tracking                    | Support                     | Medium   |
| 18 | Failed API request                | `timestamp`, `endpoint`, `user_id`, `error_message`                     | ERROR — user-facing failure                         | Support, Operational        | High     |

-----


## Section 3 - Conflicts and Resolutions

&emsp;A key conflict emerged between the **Operational** and **Regulatory/Compliance** dimensions regarding the level of detail included in logs. The Operational 
perspective prioritizes highly detailed logs (including request data, debugging information, and system-level context) to maximize observability 
and speed up debugging. While the Regulatory/Compliance dimension emphasizes minimizing the collection and storage of sensitive data (PII) 
to meet legal and ethical standards. For example, Operational logging may benefit from capturing full request payloads to debug failed API requests, while 
Regulatory concerns highlight that storing full payloads could expose sensitive user data such as personal information or credentials.

**Resolution:**
Our team decided to adopt a data minimization approach where:

- Only essential fields required for debugging and auditing are logged
- Sensitive data (e.g., passwords, full request bodies) is excluded, masked, or hashed
- Logs containing potentially sensitive metadata are access-controlled and restricted to authorized personnel
- A retention policy should be enforced to limit how long logs are stored

This balances the need for observability with privacy and compliance requirements, ensuring that MoJ remains both debuggable and secure.

-----


## Section 4 - Synthesis Reflection / STRIDE / Ethical Challenge

&emsp;During our team discussion we found that many log events overlapped across multiple dimensions, particularly login attempts, permission denied actions, and user activity 
events. These overlaps showed that the most critical logs serve multiple purposes simultaneously-supporting system operations, user transparency, and 
regulatory compliance. This let us see the importance of prioritizing shared events in the unified specification, and the specification directly addresses the 
Repudiation threat identified in the STRIDE model. This is done by recording user actions (such as logins, submissions, and data modifications) with timestamps and identifiers, 
so the MoJ ensures that actions cannot be denied after the fact. Each critical interaction is traceable, creating a reliable audit trail that supports both security investigations 
and user accountability.

**Ethical Challenge:**  
&emsp;The line between logging for security and logging for surveillance is crossed when logs collect more user data than necessary for system functionality or 
retain it longer than needed. The event closest to this boundary is API request tracking, as it can reveal detailed patterns about user behavior, including 
frequency, actions, and interaction history. To address this concern, our team has landed on the following safeguards:

- Limit logged data to only what is necessary (avoid full payload logging)
- Anonymize or hash identifiers where possible
- Restrict access to logs through role-based controls
- Implement a clear log retention policy to prevent long-term storage of user activity data

These safeguards ensure that logging remains a tool for security and reliability without becoming a mechanism for unnecessary user surveillance.

-----


## Section 5 - Team Member Information

| Members        | GitHub username | Assigned Dimensions   |
| -------------- | --------------- | --------------------- |
| Aidan Tison    | @aidtison       | Client/User           |
| Pratik Patel   | @pp31           | Operational           |
| Sam Pagano     | @sjpagano       | Operational           |
| Tiffany You    | @tiffyou        | Support/Helpdesk      | 
| Prakruti Patel | @patelprr       | Regulatory/Compliance |
