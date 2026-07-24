from dataclasses import dataclass
@dataclass
class Item:
    product_id: str
    manufacturer: str
    item_name: str
    production_state: str = 'needs verification'
    verification_status: str = 'needs verification'
