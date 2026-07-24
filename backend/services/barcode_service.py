from __future__ import annotations

def next_barcode(item_id: int) -> str:
    return f'FV{item_id:06d}'
