import threading
import time
from log import logger


def thread_task(name, count):

    while True:
        for i in range(count):
            logger.info(f"Log from {name} - message {i}")
            time.sleep(1)
            print(f"print from {name} - message {i}")
        
if __name__ == "__main__" :
    threading.Thread(target=thread_task, args=("Thread-1", 10), name="Thread-1").start()
    threading.Thread(target=thread_task, args=("Thread-2", 10), name="Thread-2").start()
    threading.Thread(target=thread_task, args=("Thread-3", 10), name="Thread-3").start()
    threading.Thread(target=thread_task, args=("Thread-4", 10), name="Thread-4").start()
    threading.Thread(target=thread_task, args=("Thread-5", 10), name="Thread-5").start()
    threading.Thread(target=thread_task, args=("Thread-6", 10), name="Thread-6").start()
    threading.Thread(target=thread_task, args=("Thread-7", 10), name="Thread-7").start()
    threading.Thread(target=thread_task, args=("Thread-8", 10), name="Thread-8").start()
    threading.Thread(target=thread_task, args=("Thread-9", 10), name="Thread-9").start()
    threading.Thread(target=thread_task, args=("Thread-10", 10), name="Thread-10").start()