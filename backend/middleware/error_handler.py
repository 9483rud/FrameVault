from __future__ import annotations
from backend.utils.helpers import fail

def register_error_handlers(app):
    @app.errorhandler(404)
    def not_found(_): return fail('Not found', 404)
