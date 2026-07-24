from backend.app import create_app

def client(tmp_path):
    return create_app(tmp_path/'test.sqlite3', seed=True).test_client()

def test_health(tmp_path):
    r = client(tmp_path).get('/api/health')
    assert r.status_code == 200
    assert r.json['data']['status'] == 'healthy'

def test_create_item_from_manufacturer_and_id_only(tmp_path):
    c = client(tmp_path)
    r = c.post('/api/items', json={'product_id':'12045','manufacturer':'Roma Moulding'})
    assert r.status_code == 201
    assert r.json['data']['item_name'] == 'Roma Tabacchino Espresso Frame'
    assert r.json['data']['production_state'] == 'in production'
    assert 'price' not in r.json['data']
    assert 'sku' not in r.json['data']
    assert 'quantity' not in r.json['data']
