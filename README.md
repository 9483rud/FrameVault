# FrameVault

FrameVault is a lightweight Python web application for picture-frame product lookup. Operators enter only a manufacturer and an ID number; FrameVault stores the static product identity and fetches live production status whenever the item is viewed.

## Quick start

```bash
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python -m backend.app
```

Open <http://localhost:5000>. The app creates `framevault.sqlite3` automatically and seeds demo manufacturers when `create_app(seed=True)` is used.

## API highlights

- `GET /api/health` — service status.
- `GET|POST /api/items` — list and create tracked product records from `product_id` and `manufacturer`.
- `GET|POST /api/manufacturers` — list and create manufacturers.
- `GET /api/search?q=term&category=frame` — search saved static records while refreshing live production status.
- `GET /api/scan/<barcode-or-product-id>` — resolve scanner input.
- `GET /api/items/<id>/label` — render label data with QR image data URI and current verification status.

Production states are `in production`, `discontinued`, or `needs verification` when the lookup source is not confident enough.
