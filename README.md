# FrameVault

FrameVault is a lightweight Python web application for picture-frame shop inventory. It manages manufacturers, frame-shop items, search, barcode/QR scans, and printable labels.

## Quick start

```bash
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python -m backend.app
```

Open <http://localhost:5000>. The app creates `framevault.sqlite3` automatically and seeds demo data when `create_app(seed=True)` is used.

## API highlights

- `GET /api/health` — service status.
- `GET|POST /api/items` — list and create inventory items.
- `POST /api/items/<id>/adjust` — adjust stock with a positive or negative delta.
- `GET|POST /api/manufacturers` — list and create manufacturers.
- `GET /api/search?q=term&category=frame` — search inventory.
- `GET /api/scan/<barcode-or-sku>` — resolve scanner input.
- `GET /api/items/<id>/label` — render label data with QR image data URI.
