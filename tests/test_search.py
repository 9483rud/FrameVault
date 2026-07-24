from backend.services.database_service import DatabaseService
from backend.services.item_service import ItemService
from backend.services.search_service import SearchService

def test_search_items(tmp_path):
    db=DatabaseService(tmp_path/'db.sqlite3'); db.initialize(); ItemService(db).create({'sku':'MAT9','name':'Blue Mat'})
    assert SearchService(db).search_items('Blue')[0]['sku'] == 'MAT9'
