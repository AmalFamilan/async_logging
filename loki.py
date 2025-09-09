import logging
import logging_loki
import time

class grafanaloki(logging.Handler):
    def __init__(self):
        super().__init__()
        self.loki_handler = logging_loki.LokiHandler(url="http://devdash.deepgrade.app:3100/api/prom/push",tags={"test_async": 'Async_test_py'})

    def emit(self, record):
        try:
            self.loki_handler.emit(record)
        except ValueError as e:
            raise
