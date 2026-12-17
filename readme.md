# FastAPI Webhook + OAuth

## Run
pip install fastapi uvicorn httpx python-dotenv pytest pytest-cov
python -m uvicorn main:app --reload --port 8000

## Test
python -m pytest --cov=. -v

## Endpoints
- POST /webhooks/customer-events - Validates HMAC-SHA256 signature
- GET /login - Redirects to GitHub OAuth
- GET /callback - Exchanges code for token, prints username
Task 2 completed.