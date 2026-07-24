from __future__ import annotations
from backend.services.qr_service import qr_data_uri

class LabelService:
    def render(self, item: dict, size: str = 'medium') -> dict:
        return {'size': size, 'title': item['name'], 'sku': item['sku'], 'barcode': item.get('barcode'), 'price': item.get('price', 0), 'qr': qr_data_uri(item.get('qr_payload') or f"framevault:item:{item['sku']}")}
