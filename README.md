# URL Shortener Service

A URL shortening microservice with local FastAPI development and AWS serverless production deployment.

## Quick Start

### Local Development
```bash
cd urlshortener/app
pip install -r requirements.txt
python -m uvicorn main:app --reload
```

Access at `http://localhost:8000`

**Requirements:**
- DynamoDB local running on `http://localhost:8000`
- Python 3.11+

### Deploy to AWS
```bash
cd urlshortener/cdk
cdk deploy
```

## How It Works

**POST `/create`** - Shorten a URL
```json
{"longUrl": "https://example.com/very/long/path"}
```

**GET `/{short_url}`** - Redirect to original URL

The service uses MD5 hashing with collision detection. Each long URL gets a unique short identifier (7+ characters) stored in DynamoDB.

## Project Structure

```
urlshortener/
├── app/              # Local FastAPI dev server
│   ├── main.py      # FastAPI app & endpoints
│   ├── tables.py    # PynamoDB models
│   ├── settings.py  # Configuration
│   └── static/      # Frontend files
└── cdk/             # AWS CDK infrastructure
    ├── app.py       # CDK entry point
    ├── cdk_stack.py # CloudFormation stack definition
    ├── lambda/      # Lambda function code
    └── tests/       # Unit tests
```

## Key Files

| File | Purpose |
|------|---------|
| `app/main.py` | FastAPI endpoints (local) |
| `cdk/lambda/handler.py` | Lambda handler (production) |
| `cdk/cdk_stack.py` | Infrastructure definition (S3, Lambda, API Gateway, DynamoDB) |
| `app/tables.py` | Database ORM models |

## Configuration

Set via environment variables (see `settings.py`):
- `DB_HOST`: DynamoDB endpoint (default: `http://localhost:8000`)
- `AWS_REGION`: AWS region (default: `eu-west-1`)
- `ENVIRONMENT`: `test` or `prod`

## Development Notes

**Important:** `app/main.py` and `cdk/lambda/handler.py` contain duplicate logic. Keep them synchronized when modifying URL shortening behavior.

## Common Commands

```bash
# Local testing
cd urlshortener/app
python -m uvicorn main:app --reload

# Synthesize CDK template
cd urlshortener/cdk
cdk synth

# Run CDK tests
pytest tests/

# Deploy changes
cdk deploy
```

## Architecture Diagram

```
┌─────────────────────────────────────┐
│     Static Website (S3)             │
│     - index.html (frontend)         │
└──────────────┬──────────────────────┘
               │
      ┌────────▼────────┐
      │  API Gateway    │
      │  POST /create   │
      │  GET /{url}     │
      └────────┬────────┘
               │
         ┌─────▼─────┐
         │  Lambda   │
         │  handler  │
         └─────┬─────┘
               │
      ┌────────▼────────────┐
      │  DynamoDB Table     │
      │  s_url ⟷ l_url     │
      └─────────────────────┘
```

