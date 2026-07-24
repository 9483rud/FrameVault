from backend.services.label_service import LabelService

def test_label_has_status_and_qr_data_uri():
    label = LabelService().render({'product_id':'A','item_name':'Alpha','manufacturer_name':'Acme','production_state':'needs verification','verification_status':'needs verification'})
    assert label['qr'].startswith('data:image/png;base64,')
    assert label['production_state'] == 'needs verification'
