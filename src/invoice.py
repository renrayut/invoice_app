from tax import calculate_total

def generate_invoice(customer_name, subtotal, invoice_number):
    total = calculate_total(subtotal)
    return {
        "customer": customer_name,
        "invoice_number": invoice_number,
        "subtotal": subtotal,
        "total": total,
    }
