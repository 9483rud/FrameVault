from backend.services.database_service import DatabaseService
from backend.services.manufacturer_service import ManufacturerService

def test_create_manufacturer(tmp_path):
    db=DatabaseService(tmp_path/'db.sqlite3'); db.initialize()
    svc=ManufacturerService(db); created=svc.create({'name':'Acme'})
    assert created['name'] == 'Acme'
