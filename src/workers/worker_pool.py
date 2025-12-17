from concurrent.futures import ThreadPoolExecutor

class WorkerPool:
    """
    WorkerPool class manages a pool of workers (threads) which process batches and files concurrently.
    """
    def __init__(self, num_workers: int):
        self.num_workers = num_workers
        self.executor = ThreadPoolExecutor(max_workers=num_workers)

    def create_workers(self):
        """
        Create and start the worker threads.
        """
        for _ in range(self.num_workers):
            self.executor.submit(self.worker_task)

    def worker_task(self):
        """
        Simulate the worker task that processes messages or files.
        """
        print("Worker processing task...")

