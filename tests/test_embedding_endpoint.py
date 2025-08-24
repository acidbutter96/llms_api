from fastapi.testclient import TestClient
import pytest

# import app after monkeypatching service implementation
from app import main as main_app
from app.services import embedding_service

client = TestClient(main_app.app)


@pytest.fixture(autouse=True)
def patch_embedding(monkeypatch):
    async def fake_get_embedding(text: str):
        return [0.1, 0.2, 0.3]
    monkeypatch.setattr(embedding_service, "get_embedding", fake_get_embedding)


def test_embed_endpoint():
    resp = client.post("/embed", json={"text": "hello world"})
    assert resp.status_code == 200
    data = resp.json()
    assert data["embedding"] == [0.1, 0.2, 0.3]
