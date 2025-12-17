import time
from queue import Queue
from threading import Thread

class MessageBatcher:
    """
    Class to handle message batching, which collects messages and processes them
    into batches, and sends them for further processing.
    """
    def __init__(self, batch_interval: int, rate: int):
        """
        Initializes the MessageBatcher with the batch interval and rate.
        :param batch_interval: The time in minutes to wait before sending the batch (5 minutes).
        :param rate: The rate of messages per minute.
        """
        self.batch_interval = batch_interval  # 5 minutes
        self.rate = rate  # 10 messages per minute
        self.queue = Queue()
        self.batch = []
    
    def emit_message(self, message):
        """
        Emits a message into the batcher.
        :param message: The incoming message to be added to the current batch.
        """
        self.batch.append(message)
    
    def process_batch(self):
        """
        Process and send the current batch to workers. Here we simulate batch processing.
        """
        print(f"Processing batch: {self.batch}")
        self.batch = []
    
    def start_batching(self):
        """
        Starts the batching process, triggering new batches every `batch_interval` minutes.
        """
        while True:
            time.sleep(self.batch_interval * 60)  # Sleep for batch_interval minutes
            if self.batch:
                self.process_batch()
