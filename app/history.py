from typing import List, Optional, Dict, Any
from datetime import datetime
import uuid

class AuditHistoryStore:
    def __init__(self):
        self._history: List[Dict[str, Any]] = []

    def add_record(self, operation: str, result: Any, details: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        record = {
            "id": str(uuid.uuid4()),
            "operation": operation,
            "result": result,
            "timestamp": datetime.utcnow().isoformat()
        }
        if details:
            record.update(details)
        self._history.append(record)
        return record

    def get_history(self, limit: int = 10) -> List[Dict[str, Any]]:
        if limit <= 0:
            return []
        return self._history[-limit:]

    def clear_history(self) -> int:
        count = len(self._history)
        self._history.clear()
        return count

audit_store = AuditHistoryStore()
