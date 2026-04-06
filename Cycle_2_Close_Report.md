# Cycle 2 Close — Security, Features & Observability
## 1. Changes This Cycle  

### Authentication & Roles (ICEX 5):    
**PR-Link:**  https://github.iu.edu/csci-p465-p565/sp26-team-06-moj/pull/14

**Summary:** Implemented authentication and role-based access control using Flask-Login, including registration, login/logout, protected admin routes, a security fix by adding @login_required, and comprehensive tests covering authentication and authorization scenarios.



### Security CI (ICEX 6):  
**PR-Link:**  https://github.iu.edu/csci-p465-p565/sp26-team-06-moj/pull/15

**Summary:** Implemented a CI security pipeline using pip-audit with proper dependency installation, integrated STRIDE threat modeling for the login endpoint, and fixed a misconfigured security check that previously scanned an empty environment.



### Rating System (ICEX 7):  
**PR-Link:** https://github.iu.edu/csci-p465-p565/sp26-team-06-moj/pull/21

**Summary:** Developed a rating system with multi-dimensional scoring, including API endpoints, validation, and idempotency enforcement using a database-level UniqueConstraint to prevent duplicate ratings per user per joke.



### Structured Logging (ICEX 8):  
**PR-Link:**  https://github.iu.edu/csci-p465-p565/sp26-team-06-moj/pull/22

**Summary:** Implemented structured JSON logging with a custom formatter, ensuring all critical events include complete metadata fields (e.g., user_id, joke_id), and fixed an issue where important audit fields were being dropped from log output.



### Bug fixes / other: [Any additional PRs merged during Cycle 2]  
**PR-Link:**

**Summary:** Resolved multiple issues across authentication, security, ratings, and logging systems, including enforcing proper authentication checks, fixing CI security configuration, ensuring database integrity constraints, and improving logging completeness for auditability.

-----

## 2. Design Choices  

### Idempotency Pattern (Ratings):    

&emsp;The team implemented an idempotent rating system using **POST** for creation and **PUT** for updates, enforcing the rule that each user may only submit one rating per joke. This decision was supported by a database-level `UniqueConstraint` on the combination of user ID and joke ID, which guarantees data integrity regardless of API behavior.
An alternative approach considered was allowing multiple ratings per user per joke, which would require removing the `UniqueConstraint` and introducing additional logic to aggregate or version ratings. However, this would complicate both the data model and API methods, making it harder to interpret user intent and maintain consistency.
The chosen approach simplifies both the API and database design while enforcing a clear business rule: a user has exactly one opinion per joke at any given time.  

### Logging Architecture:  

&emsp;The team implemented structured JSON logging with a custom formatter rather than plain text logging. This decision was driven by the need to support our needs around log data at the time, but theoertically including developers, operators, support personnel, and potential compliance requirements depending on the actual scale of the application.
Structured logging allows logs to be easily parsed, filtered, and analyzed programmatically, enabling better observability and debugging capabilities. The custom JSON formatter was designed to dynamically merge additional contextual fields into each log entry, such as user identifiers and request metadata.  
This design follows the Separation of Policy and Mechanism principle:  

- **Policy:** what gets logged (log calls in routes and business logic)
- **Mechanism:** how logs are formatted and emitted (central logging configuration and formatter)  

This separation allows the team to modify logging output formats without changing application logic, improving maintainability and flexibility.  

### Security CI Policy: 

&emsp;The team chose to implement `pip-audit` in the CI pipeline as an advisory check rather than a blocking requirement. This decision was made to balance security awareness with development velocity.
An alternative approach would have been to fail the CI pipeline on any detected vulnerability, but this could block development due to issues outside the team’s immediate control such as transitive dependencies.
By running `pip-audit` with a non-blocking configuration, the team was able ensure visibility into vulnerabilities while allowing development to continue, with the expectation that critical issues will be addressed eventually.

### Feature Modularity (Rating System):  

&emsp;The rating system was implemented as a separate module including its own routes and tests. This reflects a commitment to Separation of Concerns, ensuring that rating functionality is isolated from other parts of the application.
While this modular approach introduces some overhead in terms of structure and coordination between components, it improves maintainability, testability, and scalability. Future changes to the rating system can be made with minimal impact on unrelated features.

-----

## 3. Test Health  
### 3a. Coverage snapshot

| File                     | Stmts | Miss | Cover | Missing                          |
|--------------------------|------:|-----:|------:|----------------------------------|
| app/__init__.py          | 30    | 3    | 90%   | 21, 46–47                        |
| app/config.py            | 4     | 0    | 100%  | —                                |
| app/extensions.py        | 2     | 0    | 100%  | —                                |
| app/models.py            | 36    | 2    | 94%   | 25, 45                           |
| app/routes/__init__.py   | 0     | 0    | 100%  | —                                |
| app/routes/auth.py       | 50    | 10   | 80%   | 17, 59–68, 100–114, 133–145      |
| app/routes/jokes.py      | 30    | 0    | 100%  | —                                |
| app/routes/ratings.py    | 51    | 38   | 25%   | 12–66, 81–94, 109–148            |
| **TOTAL**                | **203** | **53** | **74%** | —                              |
The coverage report from CI indicates an overall coverage of 74%. While most modules such as configuration, extensions, and jokes routes have high coverage, the ratings route currently has lower coverage due to the complexity of handling multiple edge cases and validation logic. This highlights an area for improvement in future iterations.

### 3b. Edge cases explicitly tested  
1. test_duplicate_rating_returns_409  
GIVEN a user has already rated a joke  
WHEN they attempt to submit another rating for the same joke  
THEN the API returns a 409 Conflict and prevents duplicate entries  

2. test_invalid_score_returns_400  
GIVEN a rating score outside the valid range (1–5)  
WHEN the user submits the rating  
THEN the API returns a 400 Bad Request  

3. test_login_failure_emits_warning  
GIVEN invalid login credentials  
WHEN a login attempt is made  
THEN a WARNING log event with event="login_failure" is emitted  

4. test_rating_created_emits_log_event  
GIVEN a valid rating submission  
WHEN a user submits a rating  
THEN an INFO log event with event="rating_created" including joke_id is emitted  

### 3c. What chose not to test  
One area we did not fully test is the complete JSON formatting behavior of structured logging across all routes. While our tests verify that log events are emitted with correct levels and attributes using caplog, validating the full JSON output structure would require more complex integration testing and log parsing. Due to time constraints and the increased complexity of mocking logging infrastructure, we prioritized testing core functionality and event emission over full formatting validation.

-----

## 4. Team Retrospective  
**Start**  
- Start writing tests alongside feature development instead of after implementation to improve coverage earlier (especially for complex routes like ratings).
- Start doing short pre-PR alignment discussions to reduce rework and clarify design decisions before coding.

**Stop**  
- Stop delaying integration testing until late in the cycle, which made debugging more difficult when multiple features interacted.
- Stop relying on assumptions about CI behavior without verifying configurations (as seen in the initial security pipeline issue).

**Continue**  
- Continue dividing work by feature modules (auth, ratings, logging), which improved parallel development and ownership.
- Continue using PR reviews actively, as they helped catch issues like missing authentication checks and logging gaps.

**Cycle 3 Focus**  
The team needs to focus most on API consistency and contract clarity, since the frontend will depend heavily on predictable request/response behavior.


-----

## 5. Feed-Forward  

When a separate React frontend begins consuming our API, one major issue will be that our current routes return HTML templates instead of consistent JSON responses, which will not be usable by a frontend client. We may also encounter problems with inconsistent status codes, missing validation feedback, and unclear API contracts. Additionally, authentication handling (session-based with Flask-Login) may not integrate cleanly with a separate frontend, potentially requiring token-based authentication or adjustments to session handling.

-----
  
## 6. Ethical Reflection  

A reasonable minimum retention period for log data would be around 30 days, since that gives enough time for debugging issues, monitoring the system, and helping users, without holding onto sensitive data longer than necessary.

We would delete more sensitive details first, like IP addresses and very detailed user activity logs, because they pose higher privacy risks. At the same time, we could keep more general or anonymized data for longer to help with understanding system behavior and improving the app.

The data we would keep the longest would be important security-related events, like login attempts or permission changes, since those are necessary for investigating abuse or potential security issues.
