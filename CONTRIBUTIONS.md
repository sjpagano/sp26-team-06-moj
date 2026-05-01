# ICEX_MJ01: Founding the Ministry
* **Date:** 2026-03-03
* **Team Members Present:** `@aidtison`, `@pp31`, `@patelprr`, `@tiffyou`
* **Roles:**
    * Repo Admin: `@aidtison`
    * Process Lead: `@tiffyou`
    * Dev Lead: `@pp31`
    * QA Sentinel: `@patelprr`
* **Summary of Work:** 
    * Set up the Ministry of Jokes Flask web app.
    * Created two routes: 
        1. **GET /jokes** - returns all jokes in the app.
        2. **POST /jokes** - adds a new joke, requires a text field.
    * Built the app using an app factory (`create_app`) for clean setup.
    * Wrote the first pytest test to verify that a fresh app returns an empty list of jokes.
    * Verified that the app and tests run locally and behave as expected.
* **Planted Problem:**
    * **What was the problem?**
      Running the tests with `pytest tests/ -v` resulted in the error
      `ModuleNotFoundError: No module named 'app'`. The test file
      `tests/test_jokes.py` could not import `create_app` from the `app`
      package.

    * **How did the team identify it?**
      During QA testing we ran `pytest tests/ -v` and saw the import error.
      We then tested running `PYTHONPATH=. pytest tests/ -v`, which allowed
      the tests to run successfully. This indicated that the project root
      was not included in Python's module path.

    * **How was it resolved?**
      We created a `pytest.ini` file in the project root with:

      [pytest]
      pythonpath = .

      This ensures pytest automatically includes the project root in the
      Python path so all teammates can run `pytest tests/ -v` without
      manually setting `PYTHONPATH`.
* **Forward hook:** 
    * Process Lead will open the final, clean Pull Request from the `ice1-repo-setup` branch to `main`.
    * Make sure all required files (`app.py`, `tests/test_app.py`, `requirements.txt`, `CONTRIBUTIONS.md`, `.gitignore`) are  in the PR.
    * Assign the Team TA as a reviewer for the PR.
    * Confirm that all team members have successfully run `git pull` and can verify the app and tests locally.
---
# ICEX_MJ02: The Silliness Detector
* **Date:** 2026-03-05
* **Team Members Present:** `@sjpagano`, `@aidtison`, `@pp31`, `@patelprr`, `@tiffyou`
* **Roles:**
    * Repo Admin: `@aidtison`
    * Process Lead: `@sjpagano`
    * Dev Lead: `@tiffyou`, `@pp31`
    * QA Sentinel: `@patelprr`
* **OS Inventory:**
    * `@aidtison` — [Windows 11]
    * `@tiffyou` — [Windows 11]
    * `@pp31` — [MacOS Tahoe 26.3]
    * `@patelprr` — [MacOS Tahoe 26.2]
    * `@sjpagano` — [Windows 11]
* **Runner that picked up the first push:** `@sjpagano (Windows)`
* **Summary of Work:** Configured self-hosted runners on all team members' laptops,
  wired up the GitHub Actions CI workflow, diagnosed and fixed the heterogeneous
  environment problem.

* **Planted Problem:**
    * **What was the problem?** [Symptom — what did the job log show?]
	The CI Workflow didn't define a python environment explicitly so it used whatever python the runner had installed.
    * **Which runners failed / which passed?** [Be specific — OS matters here]
	All runners passed, so the information above about our OS Inventory applies to all the passing runners
    * **Diagnostic process:** [What did you check? What told you where the problem was?]
	We didn't directly get errors from the runners, but still managed to find the issue. It seemed to have to do with the different python versions the runners had.
    * **Fix applied:** [What changed in ci.yml and why does it solve the problem?]
	To fix this we added the python setup in the CI workflow so every runner uses the same python version

* **Forward hook:** Your CI pipeline now runs tests on every push. Next session
  (ICEX_MJ03), your data moves out of a Python list and into a real database.
  Think about what your CI pipeline will need to know about the database
  before the tests can run against it.
---
# ICEX_MJ03: The Official Ledgers
* **Date:** 2026-03-10
* **Team Members Present:** `@sjpagano`, `@tiffyou`, `@pp31`, `@aidtison`, `@patelprr`
* **Roles:**
    * Repo Admin: `@patelprr`
    * Process Lead: `@aidtison`
    * Dev Lead: `@sjpagano`, `tiffyou`
    * QA Sentinel: `@pp31`
* **Summary of Work:** Defined User and Joke SQLAlchemy models, wired the App Factory
  pattern with Flask-Migrate, initialized the database, and documented schema decisions
  including deliberate data capture choices for v1.

## Planted Problem
* **What was the problem?**
  Models imported db from app, and app imports models, so it was circular and never imported the database
  To solve this we moved the db definition to a new python file called extensions.py, and imported db from there.

## Forward Hook
Your schema is the foundation every future ICEX builds on. Next week (ICEX_MJ04),
you will write tests that verify this schema behaves correctly under valid input,
boundary conditions, and invalid input — at all three levels of the test taxonomy.
The decisions you documented today in `docs/schema.md` are the behaviors you will
be testing tomorrow.

---
# ICEX_MJ04: Upgrading the Detector
* **Date:** 2026-03-12
* **Team Members Present:** `@sjpagano`, `@aidtison`, `@tiffyou`, `@pp31`
* **Roles:**
    * Repo Admin: `@pp31`
    * Process Lead: `@sjpagano`
    * Dev Lead: `@aidtison`
    * QA Sentinel: `@tiffyou`
* **Summary of Work:** Added a parallel flake8 linting CI job; wrote a
  three-level test suite for POST /jokes using GIVEN/WHEN/THEN format;
  ran pytest --cov and observed coverage output.

## Coverage Output
(.venv) PS C:\Users\13174\sp26-team-06-moj> pytest --cov=app --cov-report=term-missing tests/
======================================================= test session starts ========================================================
platform win32 -- Python 3.13.11, pytest-9.0.2, pluggy-1.6.0
rootdir: C:\Users\13174\sp26-team-06-moj
configfile: pytest.ini
plugins: cov-7.0.0
collected 7 items

tests\test_db_init.py .                                                                                                       [ 14%]
tests\test_jokes.py .FFFFF                                                                                                    [100%]

============================================================= FAILURES =============================================================
______________________________________________________ test_submit_joke_valid ______________________________________________________

client = <FlaskClient <Flask 'app'>>

    def test_submit_joke_valid(client):
        """
        GIVEN a running MoJ application
        WHEN a POST request is made to /jokes with valid non-empty text
        THEN the response should be 201 Created
         AND the response envelope should contain the submitted text under data.data
         AND the response envelope should include the database ID of the created joke

        Level: HAPPY PATH
        """
        response = client.post(
            '/jokes',
            json={'text': 'Why did the knight cross the road? To get to the other keep.'}
        )
        assert response.status_code == 201
        data = response.get_json()
        assert data['data']['text'] == 'Why did the knight cross the road? To get to the other keep.'
>       assert isinstance(data['data'].get('id'), int)
E       AssertionError: assert False
E        +  where False = isinstance(None, int)
E        +    where None = <built-in method get of dict object at 0x0000021D24304640>('id')
E        +      where <built-in method get of dict object at 0x0000021D24304640> = {'text': 'Why did the knight cross the road? To get to the other keep.'}.get

tests\test_jokes.py:51: AssertionError
___________________________________________________ test_submit_joke_max_length ____________________________________________________

client = <FlaskClient <Flask 'app'>>

    def test_submit_joke_max_length(client):
        """
        GIVEN a running MoJ application
        WHEN a POST request is made to /jokes with text exactly 500 characters long
        THEN the response should be 201 Created
         AND the response envelope status should be 'created' (not 'ok')
         AND the stored text should not be truncated

        Level: EDGE CASE
        """
        max_text = 'A' * 500
        response = client.post('/jokes', json={'text': max_text})
        assert response.status_code == 201
        data = response.get_json()
>       assert data['status'] == 'created'
E       AssertionError: assert 'ok' == 'created'
E
E         - created
E         + ok

tests\test_jokes.py:68: AssertionError
___________________________________________________ test_submit_joke_empty_text ____________________________________________________

client = <FlaskClient <Flask 'app'>>

    def test_submit_joke_empty_text(client):
        """
        GIVEN a running MoJ application
        WHEN a POST request is made to /jokes with an empty string as the text field
        THEN the response should be 400 Bad Request
         AND the response envelope should have a top-level status of 'error'
         AND the error body should include a VALIDATION_ERROR code

        Level: ERROR CASE
        """
        response = client.post('/jokes', json={'text': ''})
        assert response.status_code == 400
        data = response.get_json()
>       assert data.get('status') == 'error'
E       assert None == 'error'
E        +  where None = <built-in method get of dict object at 0x0000021D2445D780>('status')
E        +    where <built-in method get of dict object at 0x0000021D2445D780> = {'error': {'code': 'VALIDATION_ERROR', 'message': "The 'text' field is required."}}.get

tests\test_jokes.py:85: AssertionError
_________________________________________________ test_submit_joke_over_max_length _________________________________________________

client = <FlaskClient <Flask 'app'>>

    def test_submit_joke_over_max_length(client):
        """
        GIVEN an authenticated user
        WHEN they POST to /jokes with text of 501 characters (one over the limit)
        THEN the response should be 400 Bad Request
         AND the response body should indicate the text field is too long

        Level: EDGE CASE
        """
        over_text = 'A' * 501
        response = client.post('/jokes', json={'text': over_text})
>       assert response.status_code == 400
E       assert 201 == 400
E        +  where 201 = <WrapperTestResponse streamed [201 CREATED]>.status_code

tests\test_jokes.py:100: AssertionError
_________________________________________________ test_submit_joke_whitespace_only _________________________________________________

client = <FlaskClient <Flask 'app'>>

    def test_submit_joke_whitespace_only(client):
        """
        GIVEN an authenticated user
        WHEN they POST to /jokes with text consisting entirely of whitespace
        THEN the response should be 400 Bad Request
         AND the response body should treat whitespace-only input as invalid

        Level: EDGE CASE
        """
        response = client.post('/jokes', json={'text': '   '})
>       assert response.status_code == 400
E       assert 201 == 400
E        +  where 201 = <WrapperTestResponse streamed [201 CREATED]>.status_code

tests\test_jokes.py:113: AssertionError
========================================================== tests coverage ==========================================================
_________________________________________ coverage: platform win32, python 3.13.11-final-0 _________________________________________

Name                  Stmts   Miss  Cover   Missing
---------------------------------------------------
app\__init__.py          11      0   100%
app\config.py             4      0   100%
app\extensions.py         2      0   100%
app\models.py            18      2    89%   13, 24
app\routes\jokes.py      14      0   100%
---------------------------------------------------
TOTAL                    49      2    96%
===================================================== short test summary info ======================================================
FAILED tests/test_jokes.py::test_submit_joke_valid - AssertionError: assert False
FAILED tests/test_jokes.py::test_submit_joke_max_length - AssertionError: assert 'ok' == 'created'
FAILED tests/test_jokes.py::test_submit_joke_empty_text - assert None == 'error'
FAILED tests/test_jokes.py::test_submit_joke_over_max_length - assert 201 == 400
FAILED tests/test_jokes.py::test_submit_joke_whitespace_only - assert 201 == 400
=================================================== 5 failed, 2 passed in 1.79s ====================================================
C:\Users\13174\sp26-team-06-moj\.venv\Lib\site-packages\_pytest\unraisableexception.py:33: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x0000021D243A1300>
  gc.collect()
ResourceWarning: Enable tracemalloc to get the object allocation traceback
(.venv) PS C:\Users\13174\sp26-team-06-moj>

## Individual Extension Route Assignments
| Team Member | Claimed Route / Function |
|---|---|
| `@sjpagano` | "User.__repr__" |
| `@pp31` | "Joke.__repr__" |
| `@aidtison` | "GET /jokes with data" |
| `@tiffyou` | "create_app()" |
| `@patelprr` | "GET /jokes (empty list)" |

## Forward Hook
Your test suite now specifies what POST /jokes should do — at every level.
Next week (Cycle 1 Close), your team will assess the health of the full
test suite across all routes. The gap between what you tested today and
what the full app does is the gap you will document in the Test Health block.
Start thinking now: which routes have no tests at all?

# Cycle 1 Close — moj-c1-v1.0
* **Date:** 2026-03-24
* **Team Members:** `@aidtison` (Aidan), `@pp31` (Pratik), `@tiffyou` (Tiffany), `@sjpagano` (Sam), `@patelprr (Prakruti)`
* **Summary:**  
&emsp;Cycle 1 delivered a functional Flask-based Ministry of Jokes application with a defined data model, working API endpoints, and a fully operational CI pipeline enforcing both testing and linting standards. The team established consistent development practices including structured pull requests, branch discipline, and behavioral testing. Moving into Cycle 2, the team is building on this stable foundation to expand features, improve data handling, and scale system capabilities.
* **Complexity Horizon (one sentence):** 
&emsp;The largest gap is evolving from a simple single-user MVP with basic joke submission into a scalable, multi-user system with authentication, moderation, and efficient data access patterns.

# ICEX 5: Joke-Teller Licenses
* **Date:** 2026-03-24
* **Team Members Present:** @aidtison, @pp31, @patelprr, @tiffyou
* **Roles:**
    * Repo Admin: @tiffyou
    * Process Lead: @patelprr
    * Dev Lead: @pp31
    * QA Sentinel: @aidtison
* **Summary of Work:** Implemented user authentication and authorization in MoJ using Flask-Login, including registration, login/logout, and role-based access control for protected routes. We also added tests to validate correct behavior for authenticated, unauthorized, and edge-case scenarios, ensuring the system follows proper security principles.

### Planted Problem
* **What was the bug?** The `/admin/users` route in `app/routes/auth.py` was missing the `@login_required` decorator. This allowed unauthenticated users (users without a valid session) to access the route. Flask-Login treated such users as anonymous, and the route directly checked `current_user.role`, resulting in incorrect authorization behavior.

* **How did the team identify it?** The test `test_admin_route_without_login_unauthorized` exposed the issue. It expected a 401 Unauthorized response when accessing `/admin/users` without logging in, but instead received a 403 Forbidden response. This indicated that authentication was not being enforced before checking user roles.

* **How was it resolved?** We added the `@login_required` decorator to the route so that Flask-Login first verifies whether the user is authenticated. If not, it automatically returns a 401 Unauthorized response. After authentication, the route correctly checks the user's role and returns 403 Forbidden for non-admin users. This ensures proper enforcement of authentication before authorization and aligns with the Fail-Safe Default and Complete Mediation security principles.

* **Forward Hook:** Next time, we meet the attacker. ICEX 6 applies STRIDE to the
  endpoints you just built — every route you wrote today becomes an attack surface
  to enumerate and harden.

# ICEX 6: Forging Unforgeable Licenses
* **Date:** 2026-03-26
* **Team Members Present:** `@sjpagano`, `@pp31`, `@tiffyou`, `@aidtison`
* **Roles:**
    * Repo Admin: `@pp31`
    * Process Lead: `@sjpagano`
    * Dev Lead: `@tiffyou`
    * QA Sentinel: `@aidtison`
* **Summary of Work:** [1-2 sentences on what was accomplished]
Added supply chain security scanning to the CI using things like pip audit, and used STRIDE threat modeling to POST /login and implemented a fix.

### Planted Problem
* **What was the bug?** [Describe the CI configuration issue]
We never installed our projects python dependencies:pip install -r requirements.txt before we ran pip- audit. Since it wasnt installed pip-audit scans only a empty environment so it was green.

* **How did the team identify it?** [What comparison or observation revealed it?]
We noticed that when we ran pip-audit locally it found some vulnerabilities in our dependencies. But the CI security job was coming back clean with nothing. That mismatch made it obvious the CI wasn’t actually checking our project’s packages.

* **How was it resolved?** [What change to the YAML fixed it?]
we had to add these lines :

name: Set up Python
uses: actions/setup-python@v4
with:
python-version: '3.x'
name: Install dependencies
run: pip install -r requirements.txt
all before pip audit


* **Forward Hook:** Next time, MoJ gets an opinion system. ICEX 7 adds three-axis
  attributed ratings — funniness, appropriateness, and originality. Every threat in
  your STRIDE table applies to the rating endpoints too. The security issues you
  opened today are the backlog you carry into feature development.


# ICEX 7: The Department of Conditions and Alarm

* **Date:** 2026-03-31

* **Team Members Present:** `@sjpagano`, `@aidtison`, `@pp31`, `@patelprr`, `@tiffyou`

* **Roles:**

    * Repo Admin: `@sjpagano`

    * Process Lead: `@aidtison`

    * Dev Lead: `@pp31`, `@patelprr`

    * QA Sentinel: `@tiffyou`

* **Summary of Work:** Implemented the rating system including model, API endpoints, and tests, ensuring validation,

idempotency, and proper error handling.



### Planted Problem (either one)

* **What was the bug?** The Rating model was missing a unique constraint on `(user_id, joke_id)`.

* **What was the consequence?** Duplicate ratings were allowed for the same user and joke, causing the duplicate POST test to fail. * **How was it resolved?** Added `db.UniqueConstraint('user_id', 'joke_id', name='one_rating_per_user_per_joke')` to enforce unique$

### Security Carry-Forward

* **STRIDE threat 1: Tampering**

Users could manipulate rating values (e.g., submitting values outside 1–5). This is mitigated by validating inputs at

the API layer before database insertion.

   

* **STRIDE threat 2: Repudiation**

A user could deny submitting a rating. This is addressed by associating each rating with a logged-in user (`user_id`)

and requiring authentication for all rating endpoints.


# ICEX 8: The Minutes of the Ministry
* **Date:** 2026-04-02
* **Team Members Present:** `@aidtison` (Aidan), `@pp31` (Pratik), `@tiffyou` (Tiffany), `@sjpagano` (Sam), `@patelprr (Prakruti)
* **Roles:**
    * Repo Admin: `@pp31`
    * Process Lead: `@tiffyou`
    * Dev Lead: `@aidtison`, `sjpagano`
    * QA Sentinel: `@patelprr`
* **Summary of Work:**  Set up branch and logging configuration, prepared CONTRIBUTIONS.md with W10 Team Best events, categorized events into Auth, Content, Interaction, and Error.


### Planted Problem
* **What was the bug?** The JSONFormatter failed to include certain nested fields (`user_id`, `joke_id`, `submission_status`) for some log events, especially in failure or exception cases  
* **What was the consequence?** Critical audit fields were silently dropped from log output, making it impossible to verify user actions or debug issues properly.
* **How was it resolved?** Updated the JSONFormatter to serialize all relevant fields and include default values for missing keys, making sure every significant event is a complete structured JSON object.

### Spec → Implementation Map
| Team Best Event                | Category        | Implemented?        | Notes                                                                                           |
|--------------------------------|-----------------|---------------------|-------------------------------------------------------------------------------------------------|
| Failed login attempt           | Authentication  | ✅                  | `login_failure` in POST /login; logs `event`, `attempted_username`, `endpoint`, `status_code`   |
| Successful login               | Authentication  | ✅                  | `login_success` in POST /login; logs `event`, `user_id`, `endpoint`, `status_code`              |
| User logout / session end      | Authentication  | ✅                  | `logout` in POST /logout; logs `event`, `user_id`, `endpoint`, `status_code`                    |
| Joke submission                | Content         | ✅                  | `joke_created` in POST /jokes; logs `event`, `joke_id`, `endpoint`, `status_code`               |
| Joke deletion                  | Content         | ⏳ Deferred         | No DELETE route implemented                                                                     |
| Joke rating action             | Interaction     | ✅                  | `rating_created` in POST /jokes/<id>/ratings; logs `event`, `user_id`, `joke_id`, rating fields |
| Permission denied action       | Error           | ✅                  | `admin_access_denied` in admin route; logs `event`, `user_id`, `endpoint`, `status_code`        |
| Profile update                 | Authentication  | ❌ Not Implemented  | No profile update route exists                                                                  |
| API request received           | Operational     | ❌ Not Implemented  | No global request logging middleware                                                            |
| Request lifecycle (response)   | Operational     | ❌ Not Implemented  | No response time / duration logging                                                             |
| Unhandled exception            | Error           | ❌ Not Implemented  | No global error handler logging                                                                 |
| Database write failure         | Error           | ❌ Not Implemented  | No DB error logging implemented                                                                 |
| Validation failure             | Error           | ➕ Discovered       | Partial logging in auth (invalid login), not system-wide                                        |
| DB connection health check     | Operational     | ❌ Not Implemented  | No health check system                                                                          |
| Migration applied              | Operational     | ❌ Not Implemented  | No migration logging                                                                            |
| Account creation               | Authentication  | ✅                  | `register_success` in POST /register; logs `event`, `user_id`, `endpoint`, `status_code`        |
| Password reset request         | Support         | ❌ Not Implemented  | No password reset functionality                                                                 |
| Failed API request             | Error           | ❌ Not Implemented  | No centralized failure logging                                                                  |

---


* **Evidence & Reflection:** Your JSONFormatter now emits structured JSON for every significant event. In one sentence: if MoJ were operating in production and a user claimed "I never submitted that joke," which specific log fields would you use to prove or disprove the claim?
* After Phase 2 auditing, the JSONFormatter now emits structured JSON for all critical events. In production, if a user claimed “I never submitted that joke,” the log fields `timestamp`, `user_id`, `joke_id`, `submission_status`, and `endpoint` would provide verifiable proof of whether the action occurred.
* This work demonstrates that logging now supports multiple dimensions—client accountability, operational monitoring, support troubleshooting, and regulatory compliance while minimizing sensitive data exposure. Shared events like login attempts, joke submissions, and permission denied actions provide a complete audit trail and address potential STRIDE  threats.  
  

# Cycle 2 Close — moj-c2-v1.0
* **Date:** 2026-04-06
* **Team Members:** `@aidtison`, `@pp31`, `@patelprr`, `@tiffyou`, `@sjpagano`
* **Summary:** Cycle 2 introduced core application functionality including authentication and role-based access control, a multi-dimensional rating system, structured JSON logging, and a security-aware CI pipeline. The team also fixed planted issues related to authentication enforcement, dependency scanning, database constraints, and logging completeness. Moving into Cycle 3, the team is prepared to build a frontend client while maintaining strong API design, testing practices, and observability.
* **Key Design Choice (one sentence):** Enforcing a single rating per user per joke using a database-level UniqueConstraint ensured data integrity and simplified API behavior through idempotent POST/PUT operations.

# ICEX 9: The Great Joke-O-Meter
* **Date:** 2026-04-07
* **Team Members Present:** `@sjpagano`, `@aidtison`, `@pp31`, `@patelprr`, `@tiffyou`
* **Roles:**
    * Repo Admin: `@sjpagano`
    * Process Lead: `@patelprr`
    * Dev Lead: `@pp31`, `@aiditison`
    * QA Sentinel: `@tiffyou`
* **Summary of Work:**
The team implemented the new API endpoint `GET /api/v1/jokes/count` to return the total number of jokes in the database. We added proper API documentation, structured logging, error handling, and test cases to ensure correctness and consistency.

---

### API Contract Reflection

* **Contract completeness:**
Yes, a developer who has never seen the Flask code can build a working `fetch()` call using only `docs/api.md`. The document clearly specifies the endpoint URL, HTTP method, response structure, and possible error cases. The only additional information they might need is the base URL of the deployed server if it differs from the local environment.

* **Pagination question:**
If a client consumes `GET /api/v1/jokes` with 10,000 jokes and no pagination, it would result in slow performance, high memory usage, and poor user experience because all data is loaded at once. The count endpoint helps solve this by providing the total number of jokes, allowing the client to implement pagination (e.g., loading a limited number of jokes per request and calculating total pages).

---

# ICEX 10: The Display Terminal
* **Date:** 2026-04-09
* **Team Members Present:** `@sjpagano`, `@aidtison`, `@pp31`, `@patelprr`, `@tiffyou`
* **Roles:**
    * Repo Admin: `@pp31`
    * Process Lead: `@aidtison`
    * Dev Lead: `@patelprr`, `@tiffyou`
    * QA Sentinel: `@sjpagano`
* **Summary of Work:**  The team scaffolded a React frontend using Vite, created modular components to display a hardcoded joke list and count,
and implemented interactive state to toggle the visibility of the jokes.

### Timing Report
* **Start time:** 3:00 PM
* **End time:** 3:22 PM
* **Total elapsed:** 22 Minutes
* **Biggest time sink:** Testing and trying to break the data on localhost
* **Comfort level with React after this ICEX:** 5

### Component Tree
Paste or describe the component tree for your app (see Process Lead's sketch):
* **App** — owns: [what data/state]
  * **JokeCount** — receives: [what props]
  * **JokeList** — receives: [what props]
App (state: showJokes, data: JOKES)
├── JokeCount (props: count)
├── button (toggles showJokes)
└── JokeList (props: jokes)
     ├── li (joke 1)
     ├── li (joke 2)
     └── li (joke 3)

### Reflection
* **Props vs. state:** In your own words, what is the difference between a prop and a state variable? Which component in this ICEX owns state? Which components only receive props?  
Props are data passed from a parent component down to child components and are read-only, meaning the child cannot change them. State is data that is managed within a component and can change over time, causing the component to re-render. In this ICEX, the `App` component owns the state (`showJokes`) and controls the data (`JOKES`). The `JokeCount` and `JokeList` components only receive props (`count` and `jokes`) and are responsible only for displaying information, not managing it.
* **The seam:** The `JOKES` array at the top of `App.jsx` is hardcoded. Next week, `fetch()` will replace it with data from the Flask API. Which files would need to change? Which files would stay exactly the same? What does that tell you about how this code is organized?
Only the `App.jsx` file would need to change when replacing the hardcoded `JOKES` array with a `fetch()` call to the Flask API. The `JokeList.jsx` and `JokeCount.jsx` components would stay exactly the same because they only depend on the props they receive, not where the data comes from. This shows that the code is organized using separation of concerns, where data handling and UI rendering are kept independent, making the application easier to update and maintain.


# ICEX 11: The Ministry's Two-Speed Dispatch
* **Date:** YYYY-MM-DD
* **Team Members Present:** @sjpagano`, `@aidtison`, `@pp31`, `@patelprr`, `@tiffyou`
* **Roles:**
    * Repo Admin: `@pp31
    * Process Lead: @tiffyou`
    * Dev Lead: ``@aidtison` @sjpagano
    * QA Sentinel: `@patelprr`
* **Summary of Work:** [1-2 sentences on what was accomplished]

### Separation of Concerns — The Proof
* **Which files changed** between ICEX 10 and ICEX 11? List them.
* **Which files did NOT change?** List them.
* **What does this tell you** about how the component tree is organized? In one sentence: why did the child components survive a complete data source replacement without a single edit?

### Timing Report
* **Start time:** 3:05 
* **End time:** [Clock time when DoD check completed]
* **Total elapsed:** [Minutes]
* **Biggest time sink:** [What took the longest? Node install, typing the components, understanding JSX, debugging a syntax error, something else?]
* **Comfort level with React after this ICEX:** [1–5 scale, where 1 = "completely lost" and 5 = "I could build another component from scratch"]


### CORS Reflection
* **What is CORS protecting against?** Describe the attack scenario from L11 in your own words (not a copy of the slide).
* **Why a whitelist, not a wildcard?** Your CORS config names `http://localhost:5173` specifically. What would go wrong if you used `origins="*"` and your app had authenticated endpoints?

### Contract Verification
* **Did `docs/api.md` match the actual response?** If you found a mismatch during Step 4, describe it: what did the doc say, what did the code return, and which one did you fix?

# ICEX 11: The Ministry's Two-Speed Dispatch
* **Date:** 2026-04-14
* **Team Members Present:** `@sjpagano`, `@aidtison`, `@pp31`, `@patelprr`, `@tiffyou`
* **Roles:**
    * Repo Admin: `@pp31`
    * Process Lead: `@patelprr`
    * Dev Lead: `@sjpagano` `@aidtison`
    * QA Sentinel: `@tiffyou`
* **Summary of Work:** In Phase 2, we connected the React frontend to the Flask backend using live API calls, configured CORS to allow secure communication with the frontend, verified the API contract using curl, and resolved a backend database initialization issue so both endpoints return correct data.

---

### Separation of Concerns — The Proof

* **Which files changed:**  
app/__init__.py, app/routes/api_v1/jokes.py, frontend/src/App.jsx, docs/api.md, tests/test_api_v1_jokes.py, .gitignore, CONTRIBUTIONS.md

* **Which files did NOT change:**  
frontend/src/components/JokeList.jsx, frontend/src/components/JokeCount.jsx

* **What does this tell you:**  
The child components did not require any changes because they only depend on props, not on how data is fetched, which demonstrates a clear separation between data logic and UI components.

---

### CORS Reflection

* **What is CORS protecting against?**  
CORS prevents unauthorized websites from making requests to our backend through a user’s browser and accessing sensitive data without permission, especially when users are authenticated.

* **Why a whitelist, not a wildcard?**  
Using a whitelist ensures that only trusted origins like our React frontend can access the API. If we used `origins="*"`, any website could send requests to our backend, which would be unsafe for endpoints involving user data or authentication.

---

### Contract Verification

* **Did `docs/api.md` match the actual response?**  
Yes, the API responses match the documented contract. The `GET /api/v1/jokes` endpoint returns a JSON envelope with `data` and `status`, and each joke contains exactly `id`, `text`, and `author`. The `GET /api/v1/jokes/count` endpoint correctly returns `data.count`. Initially, both endpoints returned a 500 error due to missing database tables and data, but after initializing the database and seeding test data, both endpoints now return 200 OK with the expected structure.


# ICEX 12: The Ministry Opens Its Doors
* **Date:** 2026-04-16
* **Team Members Present:** `@aidtison`, `@pp31`, `@patelprr`, `@tiffyou`
* **Roles:**
    * Repo Admin: `@tiffyou`
    * Process Lead: `@aidtison`
    * Dev Lead: `@pp31`
    * QA Sentinel: `@patelprr`
* **Summary of Work:** Implemented JSON authentication endpoints (register, login, logout, me), enforced authentication and the “take a penny”
rule on GET /api/v1/jokes, updated API documentation, and validated all endpoints against the contract using curl.

### Timing Report
* **Start time:** 3:15 PM
* **End time:** 11:11 PM
* **Total elapsed:** 476 Minutes
* **Biggest time sink:** Debugging authentication requests in PowerShell (JSON formatting and encoding issues) and verifying session cookie behavior.
* **Comfort level with React after this ICEX:** 3

### The Breaking Change
* **What changed** `GET /api/v1/jokes` now requires authentication and returns a `403 HAS_NOT_SUBMITTED` error if the user has not submitted a `joke`, instead of being publicly accessible.
* **Why did it change?** In ICEX 11, the API had no session-based authentication, so it could not identify users or enforce user-specific rules. ICEX 12 introduces Flask-Login for API routes, enabling authentication and per-user logic.
* **If this were a public API** We would introduce versioning (e.g., /api/v2/jokes) to preserve the original public endpoint while adding the new authenticated version, preventing breaking existing clients that depend on the ICEX 11 contract.

### Policy vs. Mechanism
* **Where is the "take a penny" rule enforced?** In `routes/api_v1/jokes.py` inside the `GET /api/v1/jokes route`, where it checks whether the current user has submitted a joke and returns a `403 HAS_NOT_SUBMITTED` error if not.
* **Where is the "take a penny" rule communicated to the user?** In `App.jsx`, where the UI displays a message such as “Submit your first joke to unlock the archive” when `currentUser.has_submitted` is false.
* **Why do both exist?** The backend enforces the rule to ensure it cannot be bypassed, while the frontend communicates it to the user for clarity. Without backend enforcement, users could bypass the restriction by directly calling the API.

### Session Cookie Verification
* **Open DevTools → Application → Cookies.** What is the name of the session cookie Flask set? What domain is it scoped to?  
`session` and localhost (127.0.0.1)
* **What happens if you open a private/incognito window** The login form appears because session cookies are not shared with the normal browser session, so the user is not authenticated and must log in again.


# ICEX_MJ13 — The Ministry's Inner Circle
* **Date:** 2026-04-21
* **Roles:** Repo Admin: `@sjpagano`, Process Lead: `@aidtison`, Dev Lead: `@pp31` and `@patelprr`, QA Sentinel: `@tiffyou`
* **Team Members:** `@sjpagano`, `@aidtison`, `@pp31`, `@patelprr`, `@tiffyou`
* **Summary:** During ICEX 13 we implemented a fully secured admin system using a dedicated Blueprint, a custom `@admin_required` decorator, and five admin-only endpoints for moderation and role management. We also integrated a React AdminPanel with role-based rendering and added tests to verify enforcement of RBAC. The most significant technical decision was centralizing authorization in the backend decorator, ensuring that all admin actions pass through a single, enforceable security boundary rather than relying on frontend checks.

**Reflection questions:**

1. `@admin_required` lives in the backend. Your `AdminPanel` only renders for admin
   users in React. If you removed `@admin_required` but kept the frontend conditional
   render, what would happen? How would you demonstrate the gap without modifying
   the source code?

&emsp;If `@admin_required` were removed but the frontend conditional render remained, the system would appear secure but actually be vulnerable. A non-admin user could open the browser DevTools and manually send a request such as `fetch('/api/v1/admin/jokes', { credentials: 'include' })`, and the backend would return data because no authorization check is enforced. This demonstrates that frontend guards only control visibility, not access, and highlights the gap between UX-level restrictions and actual backend security.

---
   

2. The `DELETE` endpoint hard-deletes a joke. The `PATCH .../flag` endpoint soft-deletes
   it. When would you choose soft-delete over hard-delete in a production system?
   What does the Ministry permanently lose when an admin clicks Delete instead of Flag?

&emsp;Soft-delete (flagging) is preferred in production systems when data recovery, auditing, or moderation review is important. It allows content to be hidden without permanently removing it, preserving evidence and enabling reversibility. Hard-delete permanently removes the data, meaning the Ministry loses the joke itself, its authorship, timestamps, and any moderation history. This eliminates the ability to audit decisions, restore mistakes, or analyze flagged content patterns.

---

3. The admin Blueprint lives in a separate file from your main API routes. How does
   this module-level separation apply *Principle of Least Privilege* and *Separation
   of Concerns* — not just as organizational convenience, but as a security boundary?
   What would have to change if you moved the admin routes back into the main routes file?

&emsp;Placing the admin Blueprint in a separate module enforces both Separation of Concerns and Principle of Least Privilege by isolating privileged operations from general application routes. This ensures that admin-only logic is clearly scoped and always protected by the `@admin_required` decorator, reducing the risk of accidentally exposing sensitive functionality. If admin routes were moved into the main routes file, developers would need to manually ensure each route is properly protected, increasing the likelihood of misconfiguration and weakening the security boundary.

---

### Timing Report
* **Start time:** 3:05 PM
* **End time:** 11:05 PM
* **Total elapsed:** 480 Minutes
* **Biggest time sink:** Debugging endpoint behavior and ensuring correct status codes (401 vs 403), as well as aligning implementation with documentation.
* **Comfort level with React after this ICEX:** 3


# ICEX_MJ14: Hiring a Critic-in-a-Box
* **Date:** 2026-04-23
* **Team Members Present:** @aidtison`, `@pp31`, `@patelprr`, `@tiffyou`, @sjpagano`
* **Roles:**
    * Repo Admin: @pp31`
    * Process Lead: `@tiffyou`
    * Dev Lead: `@aidtison` @patelprr
    * QA Sentinel: `@sjpagano`
* * **Summary of Work:** [1–2 sentences: what was implemented and whether CI passed]
* **Evidence & Reflection:**
    1. `parse_rating()` returns `None` when the LLM ignores your instructions, and the route stores `null` and returns 200 anyway. Is that the right behavior? What would you do differently if the caller *required* a rating?
When the parse_rating() function fails to extract a valid integer from the language model’s response, it returns None, which results in the API storing a null value for ai_rating while still returning a successful 200 response. This behavior is appropriate because the AI system is treated as a non-deterministic signal rather than a strict validator, and therefore should not cause the entire request to fail. If the system required a rating to be present, I would instead implement a retry mechanism with stricter prompting, or introduce a fallback scoring method, and potentially return a 422 error when no valid rating can be produced.

    3. The route returns 503 when Ollama is unavailable, not 500. What does each status code communicate to the client? What would a React frontend do differently with a 503 vs a 500?
The use of HTTP 503 indicates that the service is temporarily unavailable due to an external dependency failure, specifically the Ollama inference service, while the application itself remains functional. In contrast, a 500 error would indicate an internal server failure unrelated to external services. From a frontend perspective, a 503 response allows the React application to display a user-friendly message such as “AI service temporarily unavailable” and potentially offer a retry option, whereas a 500 error would be treated as an unexpected system failure and would typically result in a generic error display without retry logic.

    5. The AI rating is a signal, not a gate. A joke rated 1/10 is still visible to regular users. What would need to change — in the data model, the API, and the React UI — if the Ministry decided that jokes below 3/10 should be auto-flagged? Which named principle from L14 does that policy decision engage?
If the system were modified so that jokes receiving a rating below 3 were automatically flagged, several architectural changes would be required across the stack. In the data model, the system would need logic to automatically set flagged = True when ai_rating falls below the threshold. In the API layer, the /rate endpoint would need to incorporate moderation side effects, ensuring consistency between AI output and moderation state. In the React frontend, low-rated jokes would need to be visually distinguished or hidden from non-admin users. This design shift directly engages the L14 principle that AI outputs should be treated as advisory signals rather than authoritative control mechanisms, since over-reliance on probabilistic outputs can introduce unintended enforcement behavior.


### Timing Report
* **Start time:** 3:05
* **End time:** 4:40
* **Total elapsed:** 55 min
* **Biggest time sink:** 
During development, we encountered a migration failure caused by SQLite’s restriction that prevents adding a NOT NULL column without a default value to an existing table. The initial attempt to define the flagged column as non-nullable resulted in a migration error. The issue was resolved by modifying the column definition to include a server-side default value using server_default="0", which allowed existing rows to satisfy the constraint. This adjustment ensured the migration could proceed successfully while preserving data integrity and maintaining the NOT NULL requirement.

* **Comfort level with React after this ICEX:** 4


# W14 Extension — GHCR Image Push
* **Date:** 2026-04-24
* **Team Members:**  `@aidtison`, `@pp31`, `@patelprr`, `@tiffyou`, @sjpagano`
* **Image:** github.iu.edu/csci-p465-p565/sp26-team-06-moj/backend:latest
* **Summary:** The workflow builds the Flask backend Docker image and pushes it to GitHub Container Registry on every push to main.
* **Design note:** The workflow pushes `:latest` for easy access to the newest build and `:<SHA>` for reproducible deployments tied to a specific commit.
* 


# ICEX_MJ15: Ministry-in-a-Box
* **Date:** 2026-4-28
* **Team Members Present:** `@aidtison`, `@pp31`, `@patelprr`, `@tiffyou`
* **Roles:**
    * Repo Admin: `@pp31`
    * Process Lead: `@tiffyou`
    * Dev Lead: `@patelprr`
    * QA Sentinel: `@aidtison`
* **Summary of Work:** Containerized the full MoJ stack using Docker Compose, replacing localhost with service names. Verified that Flask, React, PostgreSQL, and Ollama run together and support end-to-end joke submission and AI rating.
* 
* **Evidence & Reflection:**
    1. Before Docker Compose, Flask connected to Ollama at `http://localhost:11434`. Why does that URL break when Flask runs inside a container? What hostname does it use instead, and why does that name resolve?
Inside a container, `localhost` refers to that container itself, not the host machine or other containers. This breaks communication because Flask cannot reach Ollama at `localhost:11434`. Instead, it uses `http://ollama:11434`, where `ollama` is the service name defined in docker-compose.yml. Docker provides internal DNS that resolves service names to container IPs, allowing containers to communicate.

    3. `depends_on: db` starts the PostgreSQL container before the backend container. Teams still hit "connection refused" on first startup. Why doesn't `depends_on` guarantee the database is ready to accept connections? What is the production solution to this problem?
`depends_on` only ensures that the PostgreSQL container starts before the backend container, but it does not guarantee that the database is ready to accept connections. The database may still be initializing when Flask tries to connect, causing "connection refused" errors. In production, this is solved using a wait-for-it script, retry logic, or health checks to ensure the database is fully ready before attempting a connection.

    5. The compose file uses `volumes: - ./backend:/app` (a bind mount) instead of copying files at build time. What developer workflow does this enable? When would you remove the bind mount and switch to a copy-only Dockerfile — and why must you do that before deploying to production?
  The bind mount (`./backend:/app`) allows developers to edit code locally and see changes instantly inside the container without rebuilding the image, enabling fast development. In production, bind mounts are removed and files are copied into the image to ensure consistency, security, and immutability. This prevents unexpected changes and ensures the deployed application is stable and reproducible.

# Cycle 3 Close — moj-c3-v1.0

* **Date:** 2026-05-01
* **Team Members:** `@aidtison`, `@pp31`, `@patelprr`, `@tiffyou`, `@sjpagano`
* **Summary:** Cycle 3 transformed MoJ from a backend-only API into a full-stack application: a React frontend, role-based admin access with `@admin_required` enforcement, an Ollama-backed AI rating pipeline, and a single-command `docker compose up` that brings up Flask, React, Postgres, and Ollama together. The full MoJ project at close is a containerized full-stack joke service with authentication, RBAC, multi-dimensional ratings, structured JSON logging, an AI rating pipeline, and a CI pipeline running test, lint, and security checks on every push.
* **Key Design Choice (one sentence):** Choosing per-route `@admin_required` over a `Blueprint.before_request` hook for visibility at the call site, accepting the default-fail-open risk that this places on PR review as the admin Blueprint grows.