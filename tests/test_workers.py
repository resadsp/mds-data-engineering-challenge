from src.workers.worker_pool import WorkerPool

def test_worker_pool():
    worker_pool = WorkerPool(num_workers=5)
    worker_pool.create_workers()
    
    # Ensure that the number of workers created matches the requested number
    assert len(worker_pool.workers) == 5, "Worker pool did not create the correct number of workers."
