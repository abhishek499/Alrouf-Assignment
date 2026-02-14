from fastapi import FastAPI
from .models import QuoteRequest, QuoteResponse
from .services import calculate_quote

app = FastAPI()

@app.post("/quote", response_model=QuoteResponse)
def create_quote(request: QuoteRequest):
    return calculate_quote(request)
