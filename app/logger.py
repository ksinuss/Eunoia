import logging
from datetime import datetime
from storage import storage
from models import ApplicationLog

class StorageLogHandler(logging.Handler):
    def __init__(self, storage):
        super().__init__()
        self.storage = storage
        self.setFormatter(logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        ))
    
    def emit(self, record):
        try:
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

def setup_logging():
    main_logger = logging.getLogger("eunoia")
    main_logger.setLevel(logging.INFO)
    
    main_logger.handlers.clear()
    
    storage_handler = StorageLogHandler(storage)
    console_handler = ConsoleLogHandler()
    
    main_logger.addHandler(storage_handler)
    main_logger.addHandler(console_handler)
    
    root_logger = logging.getLogger()
    root_logger.setLevel(logging.WARNING)
    
    return main_logger

logger = setup_logging()
__all__ = ['logger']