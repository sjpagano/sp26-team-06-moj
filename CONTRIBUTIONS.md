#### ICEX_MJ01: Founding the Ministry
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
* **Team Members Present:** `@sjpagano`, `@tiffyou`, `@pp31`, `@aidtison`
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
[Paste pytest –cov –cov-report=term-missing output here verbatim]
## Individual Extension Route Assignments
| Team Member | Claimed Route / Function |
|---|---|
| `@sjpagano` | "ADD ROUTE HERE" |
| `@pp31` | "ADD ROUTE HERE" |
| `@aidtison` | "ADD ROUTE HERE" |
| `@tiffyou` | "ADD ROUTE HERE" |

## Forward Hook
Your test suite now specifies what POST /jokes should do — at every level.
Next week (Cycle 1 Close), your team will assess the health of the full
test suite across all routes. The gap between what you tested today and
what the full app does is the gap you will document in the Test Health block.
Start thinking now: which routes have no tests at all?