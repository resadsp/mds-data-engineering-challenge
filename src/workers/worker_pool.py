# src/workers/worker_pool.py

import threading
import time

class WorkerPool:
    """
    A class that manages a pool of workers to concurrently process message batches and files.
    """

    def __init__(self, num_workers: int):
        """
        Initializes the worker pool with the specified number of workers.
        
        :param num_workers: Number of workers in the pool
        """
        self.num_workers = num_workers
        self.workers = []

    def process_batch(self, batch):
        """
        Processes a batch of messages. Simulated processing delay is introduced.
        
        :param batch: A list of messages to process
        """
        print(f"Processing batch with {len(batch)} messages")
        time.sleep(2)  # Simulate a delay for processing

    def process_file(self, file):
        """
        Processes a file. Simulated processing delay is introduced.
        
        :param file: A file to process
        """
        print(f"Processing file of size {file['size']}MB")
        time.sleep(1)  # Simulate a delay for processing

    def start_processing(self, message_batcher, file_processor):
        """
        Starts the worker threads to process message batches and files concurrently.
        
        :param message_batcher: The message batcher instance
        :param file_processor: The file processor instance
        """
        for _ in range(self.num_workers):
            threading.Thread(target=self._worker_task, args=(message_batcher, file_processor), daemon=True).start()

    def _worker_task(self, message_batcher, file_processor):
        """
        Each worker continuously checks for tasks to process: either message batches or files.
        """
        while True:
            if not message_batcher.queue.empty():
                batch = message_batcher.queue.get()  # Get the next batch to
