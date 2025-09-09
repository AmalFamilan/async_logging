import logging
import requests
import json
from datetime import datetime, timezone
from threading import Thread

# class JsonFormatter(logging.Formatter):
#     def format(self, record):
#         log_entry = {
#             "level": record.levelname,
#             "message": record.getMessage(),
#             "logger": record.name
#         }
#         return json.dumps(log_entry, default=str, ensure_ascii=False)

class AsyncLokiHandler(logging.Handler):
    def __init__(self, loki_url, labels):
        super().__init__()
        self.loki_url = loki_url
        self.labels = labels

    def emit(self, record):
        log_entry = self.format(record)
        stream = {**self.labels, "level": record.levelname.lower(),"logger": record.name}
        payload = {
            "streams": [
                {
                    "stream": stream,
                    "values": [
                        [str(int(datetime.now(timezone.utc).timestamp() * 1e9)), log_entry, record.getMessage()]
                    ],
                }
            ]
        }
        self._send_log(payload)

    def _send_log(self, payload):
        try:
            requests.post(
                f"{self.loki_url}/loki/api/v1/push",
                data=json.dumps(payload),
                headers={"Content-Type": "application/json"},
                timeout=2,
            )
        except Exception as e:
            print(f"Failed to push log to Loki: {e}")