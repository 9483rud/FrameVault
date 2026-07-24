# Architecture

FrameVault uses a compact WSGI application factory in `backend/app.py`, SQLite persistence through `DatabaseService`, and focused services for manufacturer-based product lookup, static product records, search, labels, barcodes, QR payloads, and printer queue stubs.
