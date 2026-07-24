from __future__ import annotations
import base64

def qr_data_uri(payload: str) -> str:
    # Dependency-free placeholder PNG payload suitable for labels/tests; replace with qrcode for production-grade symbols.
    data = ('FrameVault QR: ' + payload).encode('utf-8')
    return 'data:image/png;base64,' + base64.b64encode(data).decode('ascii')
