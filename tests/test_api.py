from backend.app import create_app

def client(tmp_path):
    return create_app(tmp_path/'test.sqlite3', seed=True).test_client()

def test_health(tmp_path):
    r = client(tmp_path).get('/api/health')
    assert r.status_code == 200
    assert r.json['data']['status'] == 'healthy'

def test_create_item(tmp_path):
    c = client(tmp_path)
    r = c.post('/api/items', json={'sku':'X1','name':'Test Frame','quantity':3,'price':9.5})
    assert r.status_code == 201
    assert r.json['data']['barcode'].startswith('FV')
