# Testing Reflection — ICEX_MJ04-EXT
**Route / Function:** GET /jokes (with data)  
**Author:** @aidtison  
**Date:** 2026-03-13

## Tests Written
| Test Name | Level | What It Covers |
|---|---|---|
| test_get_jokes_returns_posted_joke | HAPPY PATH | GET returns joke that was previously POSTed |
| test_get_jokes_returns_multiple | EDGE CASE | GET returns all jokes when multiple exist |
| test_get_jokes_each_has_id_and_text | EDGE CASE | Every joke in list has both id and text fields |
| test_get_jokes_invalid_method | ERROR CASE | DELETE to /jokes returns 405 Method Not Allowed |

## Coverage Output
C:\Users\aidan\GitHubReps\sp26-team-06-moj>pytest --cov=app --cov-report=term-missing tests/test_get_jokes_data_aidtison.py
======================================================== test session starts =========================================================
platform win32 -- Python 3.13.9, pytest-9.0.2, pluggy-1.6.0
rootdir: C:\Users\aidan\GitHubReps\sp26-team-06-moj
configfile: pytest.ini
plugins: cov-7.0.0
collected 4 items

tests\test_get_jokes_data_aidtison.py ....C:\Users\aidan\AppData\Local\Programs\Python\Python313\Lib\site-packages\coverage\bytecode.py:29: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x0000022CA3DFEE30>
  code = compile(text, filename or "<string>", "exec", dont_inherit=True)
ResourceWarning: Enable tracemalloc to get the object allocation traceback
                                                                                      [100%]

========================================================== warnings summary ==========================================================
tests/test_get_jokes_data_aidtison.py::test_get_jokes_returns_posted_joke
tests/test_get_jokes_data_aidtison.py::test_get_jokes_returns_multiple
tests/test_get_jokes_data_aidtison.py::test_get_jokes_returns_multiple
tests/test_get_jokes_data_aidtison.py::test_get_jokes_each_has_id_and_text
  C:\Users\aidan\AppData\Local\Programs\Python\Python313\Lib\site-packages\sqlalchemy\sql\schema.py:3624: DeprecationWarning: datetime.datetime.utcnow() is deprecated and scheduled for removal in a future version. Use timezone-aware objects to represent datetimes in UTC: datetime.datetime.now(datetime.UTC).
    return util.wrap_callable(lambda ctx: fn(), fn)  # type: ignore

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================================================== tests coverage ===========================================================
__________________________________________ coverage: platform win32, python 3.13.9-final-0 ___________________________________________

Name                  Stmts   Miss  Cover   Missing
---------------------------------------------------
app\__init__.py          13      0   100%
app\config.py             4      4     0%   3-6
app\extensions.py         2      0   100%
app\models.py            18      2    89%   14, 25
app\routes\jokes.py      19      2    89%   24, 33
---------------------------------------------------
TOTAL                    56      8    86%
=================================================== 4 passed, 4 warnings in 0.32s ====================================================
C:\Users\aidan\AppData\Local\Programs\Python\Python313\Lib\site-packages\_pytest\unraisableexception.py:33: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x0000022CA3D54E50>
  gc.collect()
ResourceWarning: Enable tracemalloc to get the object allocation traceback
C:\Users\aidan\AppData\Local\Programs\Python\Python313\Lib\site-packages\_pytest\unraisableexception.py:33: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x0000022CA3DFEA70>
  gc.collect()
ResourceWarning: Enable tracemalloc to get the object allocation traceback
C:\Users\aidan\AppData\Local\Programs\Python\Python313\Lib\site-packages\_pytest\unraisableexception.py:33: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x0000022CA3DFF1F0>
  gc.collect()
ResourceWarning: Enable tracemalloc to get the object allocation traceback

C:\Users\aidan\GitHubReps\sp26-team-06-moj>

## What Is Not Covered — and Why
The GET /jokes route is not tested for behavior when the database
contains a very large number of jokes — there is no pagination
implemented, so a large dataset would return everything in a single
response. Testing performance limits or response size boundaries
requires load testing tools outside the scope of pytest, and
pagination has not been implemented in this sprint.

## What I Learned
Writing a POST then GET sequence in a single test revealed that the
in-memory test database is fully reset between tests — something I
had to account for by posting the joke inside each test that needs
it, rather than relying on state from a previous test.
