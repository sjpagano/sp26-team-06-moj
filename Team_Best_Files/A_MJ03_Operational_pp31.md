# A_MJ03_Operational_pp31

## Dimension Focus: Operational
**Author:** @pp31

The Operational dimension covers logging that keeps MoJ running reliably
and gives developers the visibility they need to detect problems before
users report them. This document focuses on the gaps not covered by the
primary Operational submission — specifically resource health, deployment
events, and request lifecycle tracking.

---

## Recommended Log Events

### 1. Database Connection Health Check
**Fields:** timestamp, check_type, connection_status, latency_ms,
pool_size, active_connections
**Level:** WARNING (on failure), INFO (on success)
**Why:** SQLAlchemy maintains a connection pool to SQLite. If the pool
is exhausted or the database file is locked, all write operations fail
silently. Logging connection health on each request cycle surfaces this
before users see 500 errors on POST /jokes or POST /register.

### 2. Blueprint Registration at Startup
**Fields:** timestamp, blueprint_name, url_prefix, registered_routes
**Level:** INFO
**Why:** When create_app() runs, both jokes_bp and auth_bp are registered.
If a blueprint fails to register due to an import error, all routes under
it return 404 silently. Logging registration confirms the app booted
correctly and which routes are active.

### 3. Request Lifecycle — Response Time
**Fields:** timestamp, request_id, endpoint, method, status_code,
duration_ms, user_id
**Level:** INFO (under threshold), WARNING (over threshold)
**Why:** Tracks how long each request takes end to end. If POST /jokes
starts averaging 800ms after a schema change, this log catches the
regression before users notice. Threshold should be configurable —
suggest 500ms for MVP.

### 4. Migration Applied at Startup
**Fields:** timestamp, migration_id, revision, direction, duration_ms,
success
**Level:** INFO
**Why:** flask db upgrade runs migrations on deploy. If a migration
fails halfway through, the database schema is in a partial state. Logging
each migration step creates a clear record of what was applied and when,
which is critical for rollback decisions.

### 5. Rate Limit Threshold Approaching
**Fields:** timestamp, endpoint, source_ip, request_count,
window_seconds, limit
**Level:** WARNING
**Why:** MoJ has no rate limiting yet — this is a known STRIDE-D gap.
When rate limiting is added, logging when a client approaches the limit
(e.g., 80% of threshold) gives operators early warning before the limit
fires and users are blocked.

### 6. Config Override Applied
**Fields:** timestamp, config_key, source, previous_value_type,
new_value_type
**Level:** INFO
**Why:** create_app() accepts a config dict that overrides defaults.
In testing this switches to sqlite:///:memory:. In production it sets
the real database URI. Logging which overrides were applied confirms
the app is running with the intended configuration and catches cases
where test config leaks into production.

### 7. Unhandled 404 and 405 Responses
**Fields:** timestamp, endpoint_attempted, method, source_ip, user_id
**Level:** INFO
**Why:** When a client hits a route that does not exist (404) or uses
the wrong HTTP method (405), it usually means a client bug or a
misconfigured frontend. Logging these helps distinguish client errors
from server errors and surfaces integration problems early.

---

## Key Risk if Logging is Absent

If operational logging is absent, MoJ deployments become opaque. A
concrete scenario: a migration is applied in production, the app
restarts, and POST /register starts returning 500. Without migration
logging, the team does not know whether the schema change succeeded.
Without request lifecycle logging, they cannot tell if the failure is
consistent or intermittent. Without blueprint registration logging, they
cannot confirm the auth routes are even active. The team would be
debugging blind with no timeline of what changed and when.

---

## AI Tools Used

ChatGPT was used to help structure the log events, identify
gaps relative to the other Operational submission, and align field
names with the existing MoJ codebase.
