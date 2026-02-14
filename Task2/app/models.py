from typing import List, Optional
from pydantic import BaseModel

class Client(BaseModel):
    name: str
    contact: str
    lang: str = "en"  # Default to English

class Item(BaseModel):
    sku: str
    qty: int
    unit_cost: float
    margin_pct: float

class QuoteRequest(BaseModel):
    client: Client
    currency: str
    items: List[Item]
    delivery_terms: str
    notes: Optional[str] = None

class QuoteLine(BaseModel):
    sku: str
    qty: int
    unit_price: float
    total_price: float

class QuoteResponse(BaseModel):
    client_name: str
    currency: str
    lines: List[QuoteLine]
    total_amount: float
    delivery_terms: str
    notes: Optional[str]
    email_draft: str
