import pytest

from app import create_app
from app import store


@pytest.fixture
def app():
    """A fresh Flask app configured for testing."""
    app = create_app("testing")
    yield app
    store.clear_all()  # reset the fake "DB" so tests don't leak state


@pytest.fixture
def client(app):
    """An HTTP-like client for hitting routes without a real server."""
    return app.test_client()
