from __future__ import annotations
from backend.services.database_service import DatabaseService
from backend.services.product_lookup_service import ProductLookupService

class SearchService:
    def __init__(self, db: DatabaseService, lookup: ProductLookupService | None = None):
        self.db = db; self.lookup = lookup or ProductLookupService()
    def search_items(self, q: str = '', category: str | None = None):
        sql = '''SELECT items.*, manufacturers.name AS manufacturer_name FROM items
                 LEFT JOIN manufacturers ON manufacturers.id=items.manufacturer_id WHERE 1=1'''
        params = []
        if q:
            sql += ' AND (items.item_name LIKE ? OR items.product_id LIKE ? OR items.description LIKE ? OR items.barcode LIKE ?)'
            params.extend([f'%{q}%'] * 4)
        if category:
            sql += ' AND items.category=?'; params.append(category)
        rows = self.db.query(sql + ' ORDER BY items.updated_at DESC, items.item_name', tuple(params))
        return [{**row, **self.lookup.fetch_live_status(row['manufacturer_name'], row['product_id'])} for row in rows]
