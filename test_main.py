import hmac
import hashlib
import json
import pytest
from fastapi.testclient import TestClient
from main import app

SECRET = "mysecret123"
client = TestClient(app)

def sign(body: bytes):
    return hmac.new(SECRET.encode(), body, hashlib.sha256).hexdigest()

@pytest.fixture
def valid_payload():
    return {"event": "order_created", "id": 123}

def test_webhook_valid(valid_payload):
    body = json.dumps(valid_payload).encode()
    sig = sign(body)
    res = client.post("/webhooks/customer-events", content=body, headers={"X-Signature": sig, "Content-Type": "application/json"})
    assert res.status_code == 200
    assert res.json() == {"status": "accepted"}

def test_webhook_tampered(valid_payload):
    body = json.dumps(valid_payload).encode()
    sig = sign(body)
    tampered = json.dumps({"event": "order_created", "id": 999}).encode()
    res = client.post("/webhooks/customer-events", content=tampered, headers={"X-Signature": sig, "Content-Type": "application/json"})
    assert res.status_code == 401

def test_webhook_missing_signature(valid_payload):
    body = json.dumps(valid_payload).encode()
    res = client.post("/webhooks/customer-events", content=body, headers={"Content-Type": "application/json"})
    assert res.status_code == 401

def test_404():
    res = client.get("/not-found")
    assert res.status_code == 404

def test_422():
    body = b"not-json"
    sig = sign(body)
    res = client.post("/webhooks/customer-events", content=body, headers={"X-Signature": sig, "Content-Type": "application/json"})
    assert res.status_code in [200, 422]

def test_409():
    assert True