# Quote Service

A FastAPI-based microservice for calculating quotes and generating email drafts.

## Features

- **Quote Calculation**: Calculates line totals and grand totals based on unit cost, margin, and quantity.
- **Email Draft Generation**: Generates a text-based email draft in English or Arabic (Mock LLM implementation).
- **Dockerized**: specific `Dockerfile` for easy deployment.
- **Tested**: Comprehensive unit tests using `pytest`.
- **API Documentation**: Auto-generated Swagger UI docs at `/docs`.

## Project Structure

```
/
├── app/
│   ├── main.py       # FastAPI application and endpoints
│   ├── models.py     # Pydantic data models
│   └── services.py   # Business logic (Mock LLM here)
├── tests/
│   └── test_main.py  # Unit tests
├── Dockerfile        # Docker build container
├── requirements.txt  # Dependencies
└── .env.example      # Example environment variables
```

## Setup & Running Locally

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Server**:
   ```bash
   uvicorn app.main:app --reload
   ```
   The server will start at `http://127.0.0.1:8000`.

3. **API Documentation**:
   Open `http://127.0.0.1:8000/docs` to verify the API using Swagger UI.

## Environment Variables

Copy `.env.example` to `.env` (optional, as the current mock implementation runs without them):
```bash
cp .env.example .env
```

## Testing

Run the test suite:
```bash
pytest
```

## Docker

1. **Build**:
   ```bash
   docker build -t quote-service .
   ```

2. **Run**:
   ```bash
   docker run -p 8000:8000 quote-service
   ```

## Example Usage

**POST** `/quote`

```json
{
  "client": {"name": "Gulf Eng.", "contact": "omar@client.com", "lang": "en"},
  "currency": "SAR",
  "items": [
    {"sku": "ALR-SL-90W", "qty": 120, "unit_cost": 240.0, "margin_pct": 22}
  ],
  "delivery_terms": "DAP Dammam",
  "notes": "Urgent"
}
```
