from backend.services.database_service import DatabaseService
from backend.services.item_service import ItemService
from backend.services.search_service import SearchService

def test_search_items_refreshes_live_status(tmp_path):
    db=DatabaseService(tmp_path/'db.sqlite3'); db.initialize(); ItemService(db).create({'product_id':'12045','manufacturer':'Roma Moulding'})
    result = SearchService(db).search_items('12045')[0]
    assert result['item_name'] == 'Roma Tabacchino Espresso Frame'
    assert result['verification_status'] == 'verified'
