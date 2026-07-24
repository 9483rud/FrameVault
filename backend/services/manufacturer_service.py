from __future__ import annotations
from backend.services.database_service import DatabaseService
from backend.utils.validators import require

class ManufacturerService:
    def __init__(self, db: DatabaseService): self.db = db
    def list(self): return self.db.query('SELECT * FROM manufacturers ORDER BY name')
    def get(self, mid: int):
        rows = self.db.query('SELECT * FROM manufacturers WHERE id=?', (mid,)); return rows[0] if rows else None
    def create(self, data: dict):
        require(data, 'name')
        mid = self.db.execute('INSERT INTO manufacturers (name, contact_name, email, phone, website) VALUES (?,?,?,?,?)',
            (data['name'], data.get('contact_name'), data.get('email'), data.get('phone'), data.get('website')))
        return self.get(mid)
