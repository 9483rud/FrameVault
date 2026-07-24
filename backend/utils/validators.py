from __future__ import annotations
import re
EMAIL_RE = re.compile(r'^[^@\s]+@[^@\s]+\.[^@\s]+$')

def require(data: dict, *fields: str) -> None:
    missing = [f for f in fields if data.get(f) in (None, '')]
    if missing:
        raise ValueError('Missing required field(s): ' + ', '.join(missing))

def non_negative_int(value, field: str) -> int:
    try:
        number = int(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f'{field} must be an integer') from exc
    if number < 0:
        raise ValueError(f'{field} must be non-negative')
    return number

def money(value, field: str) -> float:
    try:
        number = float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f'{field} must be numeric') from exc
    if number < 0:
        raise ValueError(f'{field} must be non-negative')
    return round(number, 2)
