from __future__ import annotations
import json
import sys
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlparse
from wsgiref.simple_server import make_server

if __package__ in (None, ''):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from backend.config import BASE_DIR
from backend.services.database_service import DatabaseService
from backend.services.item_service import ItemService
from backend.services.label_service import LabelService
from backend.services.manufacturer_service import ManufacturerService
from backend.services.printer_service import PrinterService
from backend.services.search_service import SearchService

@dataclass
class Response:
    status_code: int
    json: dict | None = None
    data: bytes = b''

class TestClient:
    def __init__(self, app): self.app = app
    def get(self, path): return self.app.handle('GET', path)
    def post(self, path, json=None): return self.app.handle('POST', path, json)

class FrameVaultApp:
    def __init__(self, db_path=None, seed: bool = False):
        self.static_folder = str(BASE_DIR / 'frontend')
        self.db = DatabaseService(db_path) if db_path else DatabaseService(); self.db.initialize(seed=seed)
        self.items = ItemService(self.db); self.manufacturers = ManufacturerService(self.db)
        self.search = SearchService(self.db); self.labels = LabelService(); self.printer = PrinterService()
    def test_client(self): return TestClient(self)
    def _ok(self, data=None, status=200): return Response(status, {'ok': True, 'data': data})
    def _fail(self, message, status=400): return Response(status, {'ok': False, 'error': message})
    def handle(self, method: str, path: str, body: dict | None = None) -> Response:
        parsed = urlparse(path); parts = [unquote(p) for p in parsed.path.strip('/').split('/') if p]; qs = parse_qs(parsed.query)
        try:
            if parsed.path == '/api/health' and method == 'GET': return self._ok({'status':'healthy','app':'FrameVault'})
            if parsed.path == '/api/items' and method == 'GET': return self._ok(self.items.list())
            if parsed.path == '/api/items' and method == 'POST': return self._ok(self.items.create(body or {}), 201)
            if len(parts) == 3 and parts[:2] == ['api','items'] and method == 'GET':
                item = self.items.get(int(parts[2])); return self._ok(item) if item else self._fail('Item not found', 404)
            if len(parts) == 4 and parts[:2] == ['api','items'] and parts[3] == 'adjust' and method == 'POST':
                item = self.items.update_quantity(int(parts[2]), int((body or {}).get('delta',0))); return self._ok(item) if item else self._fail('Item not found', 404)
            if len(parts) == 4 and parts[:2] == ['api','items'] and parts[3] == 'label' and method == 'GET':
                item = self.items.get(int(parts[2])); return self._ok(self.labels.render(item, qs.get('size',['medium'])[0])) if item else self._fail('Item not found', 404)
            if len(parts) == 4 and parts[:2] == ['api','items'] and parts[3] == 'print' and method == 'POST':
                item = self.items.get(int(parts[2])); return self._ok(self.printer.print_label(self.labels.render(item))) if item else self._fail('Item not found', 404)
            if parsed.path == '/api/manufacturers' and method == 'GET': return self._ok(self.manufacturers.list())
            if parsed.path == '/api/manufacturers' and method == 'POST': return self._ok(self.manufacturers.create(body or {}), 201)
            if parsed.path == '/api/search' and method == 'GET': return self._ok(self.search.search_items(qs.get('q',[''])[0], qs.get('category',[None])[0]))
            if len(parts) == 3 and parts[:2] == ['api','scan'] and method == 'GET':
                item = self.items.by_barcode(parts[2]); return self._ok(item) if item else self._fail('No item matched scan', 404)
            if parsed.path == '/':
                data = Path(self.static_folder, 'index.html').read_bytes(); return Response(200, None, data)
            return self._fail('Not found', 404)
        except Exception as exc:
            return self._fail(str(exc), 400)
    def __call__(self, environ, start_response):
        length = int(environ.get('CONTENT_LENGTH') or 0); raw = environ['wsgi.input'].read(length) if length else b''
        body = json.loads(raw.decode() or '{}') if raw else None
        resp = self.handle(environ['REQUEST_METHOD'], environ.get('PATH_INFO','/') + (('?' + environ.get('QUERY_STRING','')) if environ.get('QUERY_STRING') else ''), body)
        payload = resp.data if resp.json is None else json.dumps(resp.json).encode()
        start_response(f'{resp.status_code} OK', [('Content-Type','application/json' if resp.json is not None else 'text/html'), ('Content-Length', str(len(payload)))])
        return [payload]

def create_app(db_path=None, seed: bool = False) -> FrameVaultApp:
    return FrameVaultApp(db_path, seed)

app = create_app()
if __name__ == '__main__':
    print('Serving FrameVault at http://127.0.0.1:5000')
    make_server('127.0.0.1', 5000, app).serve_forever()
