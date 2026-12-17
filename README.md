# parking

The price of parking in the city's car parks: `GET /fee?minutes=135` answers `{"fee": 18}`.

Before a version is built, these two must succeed:

```
ruff check .
pytest
```

Both need the packages of `requirements.txt` and `requirements-dev.txt`, and Python 3.13.

Until today one of us built the image on their laptop, when they remembered to.
