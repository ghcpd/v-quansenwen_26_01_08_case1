import pytest

from src import storage
from src.app import app


@pytest.fixture()
def client():
    # resets global DB; but not always used by tests
    storage.reset_db()
    app.testing = True
    return app.test_client()
