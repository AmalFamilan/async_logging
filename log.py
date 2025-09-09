import queue
from logging.handlers import QueueHandler, QueueListener, RotatingFileHandler
import logging
from loki import grafanaloki
from async_loki import AsyncGrafanaLokiHandler
from ai_loki_test import AsyncLokiHandler

def log_it():
    
    
    log_queue = queue.Queue()
    queue_handler = QueueHandler(log_queue)
    logger = logging.getLogger()
    
    if not logger.hasHandlers():
        
        logger.setLevel(logging.INFO)
        logger.addHandler(queue_handler)
        # loki_handler = AsyncGrafanaLokiHandler()
        loki_handler = AsyncLokiHandler("http://devdash.deepgrade.app:3100", labels={"ASYNC_test": "async_test_py"})
        # loki_handler.setFormatter(JsonFormatter())
        file_handler = RotatingFileHandler('./logs/process.log', maxBytes=1024*1024, backupCount=5)
        file_handler.setFormatter(logging.Formatter('%(asctime)s - %(threadName)s - %(levelname)s - %(message)s'))
        
        # logger.addHandler(file_handler)
        
        queue_listener = QueueListener(log_queue, file_handler, loki_handler)
        queue_listener.start() 
    return logger

logger = log_it()
