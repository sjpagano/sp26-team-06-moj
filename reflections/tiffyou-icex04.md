\# Testing Reflection — ICEX\_MJ04-EXT

Route : create\_app()

Author: @tiffyou

Date: 2026-03-13



\## Tests Written



| Test Name | Level | What It Covers |

|---|---|---|

| test\_create\_app\_happy\_path | HAPPY PATH | Ensures create\_app returns a Flask app instance |

| test\_create\_app\_edge\_case | EDGE CASE | Ensures multiple calls create separate app instances |

| test\_create\_app\_error\_case | ERROR CASE | Confirms configuration values exist |



\## Coverage Output

======================================================= test session starts ========================================================

platform win32 -- Python 3.13.11, pytest-9.0.2, pluggy-1.6.0

rootdir: C:\\Users\\13174\\sp26-team-06-moj

configfile: pytest.ini

plugins: cov-7.0.0

collected 4 items



test\_create\_app\_tiffyou.py ...                                                                                                \[ 75%]

test\_jokes.py .                                                                                                               \[100%]



========================================================== tests coverage ==========================================================

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ coverage: platform win32, python 3.13.11-final-0 \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_



Name                                                  Stmts   Miss  Cover   Missing

-----------------------------------------------------------------------------------

C:\\Users\\13174\\sp26-team-06-moj\\app\\\_\_init\_\_.py           6      0   100%

C:\\Users\\13174\\sp26-team-06-moj\\app\\routes\\jokes.py      14      6    57%   14-25

test\_create\_app\_tiffyou.py                               12      0   100%

test\_jokes.py                                            14      0   100%

-----------------------------------------------------------------------------------

TOTAL                                                    46      6    87%

======================================================== 4 passed in 1.06s =========================================================



\## What Is Not Covered and Why



Some parts of the app setup are not covered by these tests, such as how other components are connected when the app starts. Testing this would require more advanced testing methods that we have not learned yet.



\## What I Learned



This exercise showed how even simple setup functions like an application factory should have tests to verify the app initializes correctly.

