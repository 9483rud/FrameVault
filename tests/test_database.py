from backend.services.database_service import DatabaseService

def test_database_initializes(tmp_path):
    db = DatabaseService(tmp_path/'db.sqlite3'); db.initialize(seed=True)
    assert len(db.query('SELECT * FROM manufacturers')) >= 2
