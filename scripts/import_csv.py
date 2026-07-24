import csv, sys
from backend.services.database_service import DatabaseService
from backend.services.item_service import ItemService
if __name__ == '__main__':
    db=DatabaseService(); db.initialize(); svc=ItemService(db)
    with open(sys.argv[1], newline='') as fh:
        for row in csv.DictReader(fh):
            svc.create({'product_id': row['product_id'], 'manufacturer': row['manufacturer']})
