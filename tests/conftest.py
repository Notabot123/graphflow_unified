import pytest
from fastapi.testclient import TestClient
from backend.main import app

@pytest.fixture(scope="session")
def client():
    """
    FastAPI TestClient fixture that triggers the app lifespan,
    so NODE_REGISTRY is populated before any tests run.
    """
    with TestClient(app) as c:
        # entering the 'with' context triggers lifespan startup code
        yield c
