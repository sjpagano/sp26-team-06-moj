# Testing Reflection — ICEX_MJ04-EXT
**Route / Function:** Joke.__repr__
**Author:** @pp31
**Date:** 2026-03-13

## Tests Written
| Test Name | Level | What It Covers |
|---|---|---|
| test_joke_repr_happy_path | HAPPY PATH | __repr__ returns <Joke id> after db commit assigns id |
| test_joke_repr_returns_string | EDGE CASE | Return type is confirmed to be a string |
| test_joke_repr_contains_id | ERROR CASE | The joke's integer id appears in the repr output |

## Coverage Output
Name                  Stmts   Miss  Cover   Missing
---------------------------------------------------
app/__init__.py          13      0   100%
app/config.py             4      4     0%   3-6
app/extensions.py         2      0   100%
app/models.py            18      1    94%   14
app/routes/jokes.py      19     12    37%   11-12, 20-45
---------------------------------------------------
TOTAL                    56     17    70%

## What Is Not Covered — and Why
The __repr__ method is not tested before the joke is committed to the
database, when the id is still None. In that state repr(joke) would
return <Joke None>, which may or may not be the intended behavior.
Testing this edge case was deferred because it requires understanding
how SQLAlchemy assigns primary keys at flush time versus commit time,
which has not been covered in class yet.

## What I Learned
I did not expect that the id field would be None until after
db.session.commit() is called because I assumed it would be assigned at
db.session.add(). This distinction matters when writing assertions
that depend on the database assigned id.
