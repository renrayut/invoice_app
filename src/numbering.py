_counter = 1000

def next_invoice_number(tenant_id):
    global _counter
    _counter += 1
    return f"INV-{tenant_id}-{_counter}"
