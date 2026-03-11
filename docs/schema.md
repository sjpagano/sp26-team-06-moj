# MoJ Schema Decisions — ICEX_MJ03

## Models

### User
| Field | Type | Nullable | Notes |
|---|---|---|---|
| id | Int | No | Primary key |
| username | String(limit) | No | Unique Login |
| password_hash | String(limit) | No | Hashed Password |

### Joke
| Field | Type | Nullable | Notes |
|---|---|---|---|
| id | Int | No | Primary key |
| text | String(limit) | No | Joke content |
| submitted_by | Int | No | FK to user.id |
| created_at | DateTime | No | Timestamp |

## Data Capture Decisions

### Fields captured in v1 that are not displayed in v1
For each field below, explain: (1) what it enables, (2) why it cannot be reconstructed later.

- `submitted_by`:
&emsp;Submitted_by is captured in v1 even though no attribution is displayed. This field links each joke to the user who submitted it and enables future features such as user attribution, joke ownership, leaderboards, and per-user analytics. This relationship cannot be reconstructed later because once a joke is inserted without a reference to the submitting user, there is no reliable way to determine who originally created it. The cost of capturing this data is minimal (a single foreign key column), but the value is significant for future functionality. This is a deliberate MVP exception: MVP governs behavior we build, not data we can never recover.
- `created_at`:
&emsp;Created_at is captured in v1 even though timestamps are not currently displayed in the user interface. This field records the exact time a joke was submitted, which enables future features such as sorting jokes by newest submissions, analyzing submission trends over time, implementing moderation timelines, or identifying spam patterns. This information cannot be reconstructed later because once a joke is stored without its original timestamp, the exact submission time is permanently lost. Capturing this field during insertion ensures that the system preserves important historical context for future analysis and features.

## Deferred Fields
Fields explicitly excluded from v1 with a known migration path:

- `quality_score`: deferred to Cycle 3 (Ollama integration). Will be added via `flask db migrate`.  
Deferred to Cycle 3 when Ollama integration is implemented to automatically evaluate jokes; the column will be introduced later using `flask db migrate` and applied to the database with `flask db upgrade`.
