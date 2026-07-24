from __future__ import annotations

def item_payload(item: dict) -> str:
    manufacturer = item.get('manufacturer', '')
    return f"framevault:item:{manufacturer}:{item['product_id']}"
