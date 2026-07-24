from __future__ import annotations
from flask import jsonify

def ok(data=None, status: int = 200):
    return jsonify({'ok': True, 'data': data}), status

def fail(message: str, status: int = 400):
    return jsonify({'ok': False, 'error': message}), status
