from __future__ import annotations

def currency(value: float) -> str:
    return f'${value:,.2f}'

def item_payload(item: dict) -> str:
    return f"framevault:item:{item['sku']}"
