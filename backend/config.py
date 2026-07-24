from __future__ import annotations
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_PATH = Path(os.getenv('FRAMEVAULT_DB', BASE_DIR / 'framevault.sqlite3'))
SCHEMA_PATH = BASE_DIR / 'database' / 'schema.sql'
SEED_PATH = BASE_DIR / 'database' / 'seed.sql'
SECRET_KEY = os.getenv('FRAMEVAULT_SECRET', 'dev-secret-change-me')
