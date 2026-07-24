# Database

The SQLite schema stores static product data in `items`: manufacturer, product ID, item name, description, category, barcode, and QR payload. Fluctuating production state is intentionally not persisted; it is fetched by `ProductLookupService` each time a record is returned.
