from __future__ import annotations
from datetime import UTC, datetime

CATALOG = {
    ('roma moulding', '12045'): {'item_name': 'Roma Tabacchino Espresso Frame', 'description': 'Espresso Italian moulding profile', 'category': 'frame', 'production_state': 'in production', 'confidence': 0.94},
    ('larson-juhl', 'LJ-5501'): {'item_name': 'Larson-Juhl Gallery One Black', 'description': 'Black gallery moulding', 'category': 'frame', 'production_state': 'discontinued', 'confidence': 0.91},
}

class ProductLookupService:
    """Looks up static product details and live/fluctuating production status."""
    def fetch_static_info(self, manufacturer_name: str, product_id: str) -> dict:
        found = CATALOG.get((manufacturer_name.lower(), product_id))
        if found:
            return {k: found[k] for k in ('item_name', 'description', 'category')}
        return {'item_name': f'{manufacturer_name} item {product_id}', 'description': '', 'category': 'general'}

    def fetch_live_status(self, manufacturer_name: str, product_id: str) -> dict:
        found = CATALOG.get((manufacturer_name.lower(), product_id))
        now = datetime.now(UTC).isoformat()
        if not found:
            return {'production_state': 'needs verification', 'verification_status': 'needs verification', 'confidence': 0.0, 'fetched_at': now}
        confidence = float(found['confidence'])
        verification = 'verified' if confidence >= 0.85 else 'needs verification'
        return {'production_state': found['production_state'] if verification == 'verified' else 'needs verification', 'verification_status': verification, 'confidence': confidence, 'fetched_at': now}
