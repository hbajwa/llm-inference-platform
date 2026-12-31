import json
import logging
from datetime import datetime, timezone


class JsonFormatter(logging.Formatter):

    def format(self, record):
        log_entry = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "level": record.levelname,
        "logger": record.name,
        "event": getattr(record, "event", record.getMessage()),
        "model": getattr(record, "model", None),
        "operation": getattr(record, "operation", None),
        "trace_id": getattr(record, "trace_id", None),
        "span_id": getattr(record, "span_id", None)
    }

        return json.dumps(log_entry)




def configure_logging():
    handler = logging.StreamHandler()
    handler.setFormatter(JsonFormatter())

    logging.basicConfig(
        level=logging.INFO,
        handlers=[handler],
        force=True
    )