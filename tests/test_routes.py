from backend.app import create_app

def test_search_route(tmp_path):
    c = create_app(tmp_path/'test.sqlite3', seed=True).test_client()
    r = c.get('/api/search?q=Frame')
    assert r.status_code == 200
    assert r.json['ok'] is True
