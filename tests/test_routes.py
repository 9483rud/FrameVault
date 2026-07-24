from backend.app import create_app

def test_search_route(tmp_path):
    c = create_app(tmp_path/'test.sqlite3', seed=True).test_client()
    c.post('/api/items', json={'product_id':'LJ-5501','manufacturer':'Larson-Juhl'})
    r = c.get('/api/search?q=LJ-5501')
    assert r.status_code == 200
    assert r.json['data'][0]['production_state'] == 'discontinued'
