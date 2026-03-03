#### ICEX_MJ01: Founding the Ministry
* **Date:** YYYY-MM-DD
* **Team Members Present:** `@aidtison`, `@pp31`, `@patelprr`, `@tiffyou`
* **Roles:**
    * Repo Admin: `@aidtison`
    * Process Lead: `@tiffyou`
    * Dev Lead: `@pp31`
    * QA Sentinel: `@patelprr`
* **Summary of Work:** [Fill in after work]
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
* **Forward hook:** [Next ICEX instructions]
