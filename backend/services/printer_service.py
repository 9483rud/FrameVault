from __future__ import annotations
class PrinterService:
    def print_label(self, label: dict) -> dict:
        return {'queued': True, 'label': label}
