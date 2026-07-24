from __future__ import annotations
from backend.services.database_service import DatabaseService

def audit(db: DatabaseService, action: str, entity: str, entity_id: int | None = None, details: str = '') -> None:
    db.execute('INSERT INTO audit_logs (action, entity, entity_id, details) VALUES (?,?,?,?)', (action, entity, entity_id, details))
