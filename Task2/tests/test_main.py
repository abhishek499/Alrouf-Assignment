from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_quote_valid():
    payload = {
        "client": {"name": "Test Client", "contact": "test@example.com", "lang": "en"},
        "currency": "USD",
        "items": [
            {"sku": "ITEM-1", "qty": 10, "unit_cost": 100.0, "margin_pct": 20.0}
        ],
        "delivery_terms": "DAP Test",
        "notes": "Test notes"
    }
    response = client.post("/quote", json=payload)
    assert response.status_code == 200
    data = response.json()
    
    # Calculation check: 100 * (1 + 0.20) * 10 = 120 * 10 = 1200
    assert data["total_amount"] == 1200.0
    assert len(data["lines"]) == 1
    assert data["lines"][0]["total_price"] == 1200.0
    assert "email_draft" in data
    assert "Subject: Price Quote" in data["email_draft"]

def test_create_quote_arabic():
    payload = {
        "client": {"name": "العميل", "contact": "ar@example.com", "lang": "ar"},
        "currency": "SAR",
        "items": [
            {"sku": "ITEM-AR", "qty": 5, "unit_cost": 50.0, "margin_pct": 10.0}
        ],
        "delivery_terms": "DAP Riyadh",
        "notes": "ملاحظات"
    }
    response = client.post("/quote", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "الموضوع: عرض سعر" in data["email_draft"]

def test_create_quote_zero_items():
    payload = {
        "client": {"name": "Empty Client", "contact": "empty@example.com", "lang": "en"},
        "currency": "USD",
        "items": [],
        "delivery_terms": "None",
        "notes": None
    }
    response = client.post("/quote", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["total_amount"] == 0.0
    assert data["lines"] == []
