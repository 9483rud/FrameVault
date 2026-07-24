from __future__ import annotations
from backend.services.qr_service import qr_data_uri

class LabelService:
    def render(self, item: dict, size: str = 'medium') -> dict:
        payload = item.get('qr_payload') or f"framevault:item:{item.get('manufacturer_name','')}:{item['product_id']}"
        return {'size': size, 'title': item['item_name'], 'product_id': item['product_id'], 'manufacturer': item.get('manufacturer_name'), 'production_state': item.get('production_state'), 'verification_status': item.get('verification_status'), 'qr': qr_data_uri(payload)}
