from __future__ import annotations
from backend.services.barcode_service import next_barcode
from backend.services.database_service import DatabaseService
from backend.services.product_lookup_service import ProductLookupService
from backend.utils.formatter import item_payload
from backend.utils.validators import require

class ItemService:
    def __init__(self, db: DatabaseService, lookup: ProductLookupService | None = None):
        self.db = db
        self.lookup = lookup or ProductLookupService()

    def _with_live_status(self, item: dict | None) -> dict | None:
        if not item:
            return None
        live = self.lookup.fetch_live_status(item['manufacturer_name'], item['product_id'])
        return {**item, **live}

    def list(self):
        rows = self.db.query('''SELECT items.*, manufacturers.name AS manufacturer_name FROM items
            LEFT JOIN manufacturers ON manufacturers.id=items.manufacturer_id ORDER BY items.item_name''')
        return [self._with_live_status(row) for row in rows]

    def get(self, item_id: int):
        rows = self.db.query('''SELECT items.*, manufacturers.name AS manufacturer_name FROM items
            LEFT JOIN manufacturers ON manufacturers.id=items.manufacturer_id WHERE items.id=?''', (item_id,))
        return self._with_live_status(rows[0]) if rows else None

    def by_barcode(self, code: str):
        rows = self.db.query('''SELECT items.*, manufacturers.name AS manufacturer_name FROM items
            LEFT JOIN manufacturers ON manufacturers.id=items.manufacturer_id WHERE items.barcode=? OR items.product_id=?''', (code, code))
        return self._with_live_status(rows[0]) if rows else None

    def create(self, data: dict):
        require(data, 'product_id', 'manufacturer')
        manufacturer = self._get_or_create_manufacturer(data['manufacturer'])
        static = self.lookup.fetch_static_info(manufacturer['name'], str(data['product_id']))
        item_id = self.db.execute('''INSERT INTO items
            (product_id,manufacturer_id,item_name,description,category,barcode,qr_payload,static_source)
            VALUES (?,?,?,?,?,?,?,?)''', (str(data['product_id']), manufacturer['id'], static['item_name'], static.get('description',''), static.get('category','general'), data.get('barcode'), None, 'manufacturer lookup'))
        barcode = data.get('barcode') or next_barcode(item_id)
        self.db.execute('UPDATE items SET barcode=?, qr_payload=?, updated_at=CURRENT_TIMESTAMP WHERE id=?', (barcode, item_payload({'product_id': data['product_id'], 'manufacturer': manufacturer['name']}), item_id))
        return self.get(item_id)

    def _get_or_create_manufacturer(self, name: str) -> dict:
        rows = self.db.query('SELECT * FROM manufacturers WHERE lower(name)=lower(?)', (name,))
        if rows:
            return rows[0]
        mid = self.db.execute('INSERT INTO manufacturers (name) VALUES (?)', (name,))
        return self.db.query('SELECT * FROM manufacturers WHERE id=?', (mid,))[0]
