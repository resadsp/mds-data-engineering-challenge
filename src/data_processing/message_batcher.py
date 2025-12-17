# src/data_processing/message_batcher.py

import random
import time
from queue import Queue

class MessageBatcher:
    """
    This class simulates the emission of messages according to a Poisson distribution.
    It creates minibatches of messages that arrive within a defined time window.
    """

    def __init__(self, batch_interval: int, rate: int):
        """
        Initializes the message batcher with batch interval and message rate.
        
        :param batch_interval: Time in minutes to group messages (default is 5 minutes)
        :param rate: Rate of message generation (messages per minute)
        """
        self.batch_interval = batch_interval
        self.rate = rate
        self.queue = Queue()  # Queue to hold messages temporarily
        self._running = True

    def emit_message(self):
        """
        Simulates the emission of messages following a Poisson distribution.
        This method continuously emits messages to the queue at a specified rate.
        """
        while self._running:
            wait_time = random.expovariate(self.rate / 60.0)  # Poisson waiting time in minutes
            time.sleep(wait_time)  # Simulate waiting between messages
            message = f"Message at {time.time()}"
            self.queue.put(message)  # Put the message into the queue

    def start_batching(self):
        """
        This method collects messages for a defined batch interval and processes them.
        Once the interval has passed, a minibatch is sent for processing.
        """
        while self._running:
            batch = []
            start_time = time.time()

            # Collect messages for 5 minutes (or defined batch interval)
            while time.time() - start_time < self.batch_interval * 60:
                if not self.queue.empty():
                    batch.append(self.queue.get())
                else:
                    time.sleep(1)  # Sleep to prevent busy-waiting

            # Process the batch (simulated)
            print(f"Minibatch ready with {len(batch)} messages.")
            # worker_pool.process_batch(batch)  # In real code, send the batch to the worker pool
