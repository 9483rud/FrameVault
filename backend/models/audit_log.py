from dataclasses import dataclass
@dataclass
class AuditLog:
    action: str
    entity: str
