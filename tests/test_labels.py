from backend.services.label_service import LabelService

def test_label_has_qr_data_uri():
    label = LabelService().render({'sku':'A','name':'Alpha','price':1})
    assert label['qr'].startswith('data:image/png;base64,')
