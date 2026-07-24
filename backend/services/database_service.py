from __future__ import annotations
import sqlite3
from pathlib import Path
from typing import Any
from backend.config import DATABASE_PATH, SCHEMA_PATH, SEED_PATH

class DatabaseService:
    def __init__(self, path: str | Path = DATABASE_PATH):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.path)
        conn.row_factory = sqlite3.Row
        conn.execute('PRAGMA foreign_keys = ON')
        return conn

    def initialize(self, seed: bool = False) -> None:
        with self.connect() as conn:
            self._drop_legacy_items(conn)
            conn.executescript(SCHEMA_PATH.read_text())
            if seed:
                conn.executescript(SEED_PATH.read_text())

    def _drop_legacy_items(self, conn: sqlite3.Connection) -> None:
        rows = conn.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='items'").fetchall()
        if not rows:
            return
        columns = {row['name'] for row in conn.execute('PRAGMA table_info(items)').fetchall()}
        if 'product_id' not in columns:
            conn.execute('DROP TABLE items')

    def query(self, sql: str, params: tuple[Any, ...] = ()) -> list[dict[str, Any]]:
        with self.connect() as conn:
            return [dict(r) for r in conn.execute(sql, params).fetchall()]

    def execute(self, sql: str, params: tuple[Any, ...] = ()) -> int:
        with self.connect() as conn:
            cur = conn.execute(sql, params)
            return int(cur.lastrowid or cur.rowcount)
