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
