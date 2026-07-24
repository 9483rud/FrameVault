from __future__ import annotations
from backend.services.database_service import DatabaseService
from backend.services.barcode_service import next_barcode
from backend.utils.formatter import item_payload
from backend.utils.validators import money, non_negative_int, require

class ItemService:
    def __init__(self, db: DatabaseService): self.db = db
    def list(self):
        return self.db.query('''SELECT items.*, manufacturers.name AS manufacturer_name FROM items
            LEFT JOIN manufacturers ON manufacturers.id=items.manufacturer_id ORDER BY items.name''')
    def get(self, item_id: int):
        rows = self.db.query('SELECT * FROM items WHERE id=?', (item_id,)); return rows[0] if rows else None
    def by_barcode(self, code: str):
        rows = self.db.query('SELECT * FROM items WHERE barcode=? OR sku=?', (code, code)); return rows[0] if rows else None
    def create(self, data: dict):
        require(data, 'sku', 'name')
        qty = non_negative_int(data.get('quantity', 0), 'quantity')
        reorder = non_negative_int(data.get('reorder_level', 0), 'reorder_level')
        unit_cost = money(data.get('unit_cost', 0), 'unit_cost'); price = money(data.get('price', 0), 'price')
        item_id = self.db.execute('''INSERT INTO items
            (sku,name,description,category,manufacturer_id,barcode,quantity,reorder_level,location,unit_cost,price)
            VALUES (?,?,?,?,?,?,?,?,?,?,?)''', (data['sku'], data['name'], data.get('description',''), data.get('category','general'), data.get('manufacturer_id'), data.get('barcode'), qty, reorder, data.get('location',''), unit_cost, price))
        item = self.get(item_id)
        barcode = item.get('barcode') or next_barcode(item_id)
        self.db.execute('UPDATE items SET barcode=?, qr_payload=?, updated_at=CURRENT_TIMESTAMP WHERE id=?', (barcode, item_payload({'sku': data['sku']}), item_id))
        return self.get(item_id)
    def update_quantity(self, item_id: int, delta: int):
        item = self.get(item_id)
        if not item: return None
        new_qty = non_negative_int(item['quantity'] + int(delta), 'quantity')
        self.db.execute('UPDATE items SET quantity=?, updated_at=CURRENT_TIMESTAMP WHERE id=?', (new_qty, item_id))
        return self.get(item_id)
