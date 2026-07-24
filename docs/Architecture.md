# Architecture

FrameVault uses a compact Flask application factory in `backend/app.py`, SQLite persistence through `DatabaseService`, focused services for inventory, manufacturers, search, labels, barcodes, QR generation, and printer queue stubs, plus static HTML/CSS/JS frontend pages.
