# Flask REST API Testing Demo

A minimal Flask REST API (in-memory store, no database yet) built to
demonstrate **unit tests** vs **integration tests** with `pytest`.

## Project Structure

```
flask_testing_demo/
├── app/
│   ├── __init__.py       # application factory (create_app)
│   ├── routes.py         # /vehicles REST endpoints
│   ├── store.py          # in-memory "database" (plain dict)
│   ├── validators.py     # plate-format validation logic
│   └── mpesa.py          # example external HTTP call (for mocking demo)
├── tests/
│   ├── conftest.py       # shared pytest fixtures (app, client)
│   ├── unit/
│   │   ├── test_store.py
│   │   ├── test_validators.py
│   │   └── test_mpesa.py
│   └── integration/
│       └── test_vehicle_api.py
├── run.py                # local dev server entrypoint
├── requirements.txt
├── pytest.ini
└── README.md
```

## 1. Setup

Requires Python 3.9+.

```bash
# from the project root
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install -r requirements.txt
```

## 2. Run the API locally

```bash
python run.py
```

The API will be available at `http://127.0.0.1:5000`. Try it:

```bash
curl -X POST http://127.0.0.1:5000/vehicles \
  -H "Content-Type: application/json" \
  -d '{"plate": "KDA 123B", "owner": "Joseph"}'

curl http://127.0.0.1:5000/vehicles/KDA%20123B
```

Note: the store is in-memory, so data resets every time you restart the server.

## 3. Run the tests

Run everything:

```bash
pytest
```

Run with verbose output:

```bash
pytest -v
```

Run only unit tests (fast, no Flask app/client involved):

```bash
pytest tests/unit/ -v
```

Run only integration tests (uses Flask's `test_client`):

```bash
pytest tests/integration/ -v
```

Run a single file or test:

```bash
pytest tests/unit/test_validators.py -v
pytest tests/unit/test_validators.py::test_valid_plate -v
```

Run with coverage:

```bash
pytest --cov=app tests/
```

## 4. What each test layer covers

| Layer | Files | What it checks | Speed |
|---|---|---|---|
| **Unit** | `tests/unit/test_store.py`, `test_validators.py` | Pure functions/logic in isolation, no Flask involved | Milliseconds |
| **Unit (mocked)** | `tests/unit/test_mpesa.py` | External HTTP call logic, with `requests.post` mocked via `unittest.mock.patch` | Milliseconds, no real network call |
| **Integration** | `tests/integration/test_vehicle_api.py` | Full request → route → store → JSON response cycle, via Flask's `test_client` | Slower, but exercises the real app |

## 5. Key concepts demonstrated

- **Application factory pattern** (`create_app`) — lets tests spin up an isolated
  Flask app configured for testing, separate from the "real" app.
- **Pytest fixtures** (`app`, `client` in `conftest.py`) — set up a fresh app/client
  before each test and reset the in-memory store afterward.
- **Mocking external dependencies** (`@patch` in `test_mpesa.py`) — avoids making
  real network calls during tests.
- **`test_client()`** — sends real HTTP-style requests (`.get`, `.post`, `.delete`)
  through your actual Flask routes without needing a running server.

## 6. Next steps (not included yet)

- Swap `app/store.py` for a real database (e.g. SQLAlchemy + SQLite/Postgres).
  When you do, only `store.py` and the `conftest.py` cleanup logic need to change —
  the integration tests should keep passing largely unchanged.
- Add authentication/role-based tests (dealer/mechanic/police-style tokens).
- Add a `tests/integration/test_auth_api.py` once auth exists.
