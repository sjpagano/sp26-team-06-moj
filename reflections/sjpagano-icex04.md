\# Testing Reflection — ICEX\_MJ04-EXT

\*\*Route / Function:\*\* User.repr

\*\*Author:\*\* @sjpagano

\*\*Date:\*\* 2026-03-13



\## Tests Written

| Test Name | Level | What It Covers |

|---|---|---|

| test\_repr\_happy\_path | HAPPY PATH | Normal username string, verifies `repr` returns `"<User {username}>"`. |

| test\_repr\_edge\_case\_unicode\_and\_whitespace | EDGE CASE | Username contains unicode and leading/trailing whitespace; verifies exact string preservation in `repr`. |

| test\_repr\_error\_case\_missing\_username\_attribute | ERROR CASE | Simulates a malformed instance with missing `username`; accepts either `AttributeError` or `"<User None>"`. |





\## Coverage Output

Name                              Stmts   Miss  Cover   Missing

---------------------------------------------------------------

app\\models.py 			   18 	   1 	  94% 	  24

\## What Is Not Covered — and Why

Everything for User.repr is covered. What is missing is the Joke.repr which is covered by someone else. I managed to cover all that I needed to with my tests.



\## What I Learned

Writing a test suite for a small function helped me understand how something that may not take a lot of time can help to ensure a working program, which is crucial.
These test concepts can be scaled up as we write larger functions and methods.

