from .models import QuoteRequest, QuoteResponse, QuoteLine

def calculate_quote(request: QuoteRequest) -> QuoteResponse:
    lines = []
    total_amount = 0.0

    for item in request.items:
        # Logic: price per line = unit_cost × (1 + margin_pct%) × qty
        unit_price = item.unit_cost * (1 + item.margin_pct / 100)
        line_total = unit_price * item.qty
        
        lines.append(QuoteLine(
            sku=item.sku,
            qty=item.qty,
            unit_price=round(unit_price, 2),
            total_price=round(line_total, 2)
        ))
        total_amount += line_total

    # Mock LLM for Email Draft
    email_draft = generate_email_draft(request, total_amount)

    return QuoteResponse(
        client_name=request.client.name,
        currency=request.currency,
        lines=lines,
        total_amount=round(total_amount, 2),
        delivery_terms=request.delivery_terms,
        notes=request.notes,
        email_draft=email_draft
    )

def generate_email_draft(request: QuoteRequest, total_amount: float) -> str:
    lang = request.client.lang.lower()
    client_name = request.client.name
    currency = request.currency
    terms = request.delivery_terms
    notes = request.notes or "None" # Handle None notes

    if lang == "ar":
        # Arabic Draft
        return (
            f"الموضوع: عرض سعر لـ {client_name}\n\n"
            f"عزيزي العميل،\n\n"
            f"بناءً على طلبكم، يسرنا تقديم عرض السعر التالي:\n"
            f"الإجمالي: {round(total_amount, 2)} {currency}\n"
            f"شروط التسليم: {terms}\n"
            f"ملاحظات: {notes}\n\n"
            f"مع التحية،\nفريق المبيعات"
        )
    else:
        # English Draft (Default)
        return (
            f"Subject: Price Quote for {client_name}\n\n"
            f"Dear Client,\n\n"
            f"Based on your request, we are pleased to offer the following quote:\n"
            f"Total Amount: {round(total_amount, 2)} {currency}\n"
            f"Delivery Terms: {terms}\n"
            f"Notes: {notes}\n\n"
            f"Best regards,\nSales Team"
        )
