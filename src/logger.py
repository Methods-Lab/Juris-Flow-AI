import logging
import json
import sys
from datetime import datetime
from typing import Any, Dict, Optional

class StructuredLogger:
    """
    FAAMG-standard structured logger for production environments.
    Supports JSON output for ELK stack / Datadog / CloudWatch.
    """
    def __init__(self, name: str, level: int = logging.INFO):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(level)
        
        # Remove existing handlers
        if self.logger.hasHandlers():
            self.logger.handlers.clear()
            
        # Add console handler
        handler = logging.StreamHandler(sys.stdout)
        self.logger.addHandler(handler)
        
    def _format_message(self, level: str, message: str, extra: Optional[Dict[str, Any]] = None) -> str:
        log_payload = {
            "timestamp": datetime.utcnow().isoformat(),
            "level": level,
            "logger": self.logger.name,
            "message": message,
        }
        if extra:
            log_payload.update(extra)
        return json.dumps(log_payload)

    def info(self, message: str, **kwargs):
        formatted = self._format_message("INFO", message, kwargs)
        self.logger.info(formatted)

    def error(self, message: str, **kwargs):
        formatted = self._format_message("ERROR", message, kwargs)
        self.logger.error(formatted)

    def warning(self, message: str, **kwargs):
        formatted = self._format_message("WARNING", message, kwargs)
        self.logger.warning(formatted)

    def debug(self, message: str, **kwargs):
        formatted = self._format_message("DEBUG", message, kwargs)
        self.logger.debug(formatted)

def get_logger(name: str) -> StructuredLogger:
    return StructuredLogger(name)
