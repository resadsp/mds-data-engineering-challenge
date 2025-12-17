from threading import Thread

class WorkerPool:
    """
    WorkerPool class manages a pool of workers (threads) which process batches and files concurrently.
    """
    def __init__(self, num_workers: int):
        """
        Initializes the WorkerPool with a specified number of workers.
        :param num_workers: Number of worker threads in the pool.
        """
        self.num_workers = num_workers
        self.workers = []
    
    def create_workers(self):
        """
        Creates and starts the worker threads.
        """
        for _ in range(self.num_workers):
            worker = Thread(target=self.worker_task)
            self.workers.append(worker)
            worker.start()
    
    def worker_task(self):
        """
        Simulate the worker task that processes messages or files.
        """
        print("Worker processing task...")
