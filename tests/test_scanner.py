from backend.services.barcode_service import next_barcode

def test_next_barcode():
    assert next_barcode(42) == 'FV000042'
