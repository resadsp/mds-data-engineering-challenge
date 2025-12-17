import time
import logging
from queue import Queue
from threading import Thread

# Set up logger
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

class MessageEmitter:
    """
    Class for emitting messages into the batching system.
    """
    def emit(self, message):
        """
        Emits a message into the batcher.
        :param message: The incoming message to be added to the current batch.
        """
        raise NotImplementedError


class MessageBatcher(MessageEmitter):
    """
    Class to handle message batching, collects messages and processes them into batches.
    """
    def __init__(self, batch_interval: int, rate: int, max_batch_size: int = 100):
        self.batch_interval = batch_interval  # minutes
        self.rate = rate  # messages per minute
        self.max_batch_size = max_batch_size
        self.queue = Queue()
        self.batch = []
        self.message_count = 0
        self.processed_batches = 0
        logging.info(f"Batcher initialized with interval: {batch_interval} minutes, max size: {max_batch_size}")

    def emit(self, message):
        """
        Add a message to the current batch.
        """
        if len(self.batch) >= self.max_batch_size:
            logging.info(f"Batch is full, processing batch: {self.batch}")
            self.process_batch()
        self.batch.append(message)
        self.message_count += 1
        logging.info(f"Message emitted: {message}")

    def process_batch(self):
        """
        Process the current batch and clear it.
        """
        self.processed_batches += 1
        logging.info(f"Processing batch {self.processed_batches}, total messages: {self.message_count}")
        self.batch = []

    def start_batching(self):
        """
        Starts the batching process, triggering new batches every `batch_interval` minutes.
        """
        while True:
            time.sleep(self.batch_interval * 60)  # Wait for batch interval
            if self.batch:
                self.process_batch()
