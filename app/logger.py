import logging
from datetime import datetime

class StorageLogHandler(logging.Handler):
    def __init__(self, storage):
        super().__init__()
        self.storage = storage
        self.setFormatter(logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        ))
    
    def emit(self, record):
        try:
            from models import ApplicationLog
            log_data = ApplicationLog(
                timestamp=datetime.fromtimestamp(record.created),
                level=record.levelname,
                message=self.format(record)
            )
            self.storage.add_application_log(log_data)
        except Exception:
            self.handleError(record)

class ConsoleLogHandler(logging.StreamHandler):
    def __init__(self):
        super().__init__()
        self.setFormatter(logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        ))

def setup_logging(storage):
    root_logger = logging.getLogger()
    root_logger.setLevel(logging.INFO)
    root_logger.handlers.clear()
    
    storage_handler = StorageLogHandler(storage)
    console_handler = ConsoleLogHandler()
    
    root_logger.addHandler(storage_handler)
    root_logger.addHandler(console_handler)

logger = logging.getLogger("eunoia")
__all__ = ['logger']