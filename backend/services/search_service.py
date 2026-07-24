from __future__ import annotations
from backend.services.database_service import DatabaseService

class SearchService:
    def __init__(self, db: DatabaseService): self.db = db
    def search_items(self, q: str = '', category: str | None = None):
        sql = '''SELECT items.*, manufacturers.name AS manufacturer_name FROM items
                 LEFT JOIN manufacturers ON manufacturers.id=items.manufacturer_id WHERE 1=1'''
        params = []
        if q:
            sql += ' AND (items.name LIKE ? OR items.sku LIKE ? OR items.description LIKE ? OR items.barcode LIKE ?)'
            params.extend([f'%{q}%'] * 4)
        if category:
            sql += ' AND items.category=?'; params.append(category)
        sql += ' ORDER BY items.updated_at DESC, items.name'
        return self.db.query(sql, tuple(params))
