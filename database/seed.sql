INSERT OR IGNORE INTO manufacturers (name, website) VALUES
('Roma Moulding', 'https://www.romamoulding.com'),
('Larson-Juhl', 'https://www.larsonjuhl.com');
INSERT OR IGNORE INTO items (sku, name, description, category, manufacturer_id, barcode, quantity, reorder_level, location, unit_cost, price)
VALUES
('FRAME-001', 'Black Gallery Frame 8x10', 'Matte black wood frame', 'frame', 1, 'FV000001', 12, 4, 'A1', 8.50, 19.99),
('MAT-001', 'White Mat Board 11x14', 'Conservation grade mat board', 'mat', 2, 'FV000002', 30, 10, 'B2', 2.25, 7.99);
