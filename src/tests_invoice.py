from invoice import generate_invoice

def test_generate_invoice():
    result = generate_invoice("ACME Co", 100, "TEN1-1001")
    assert result["total"] == 110.0
