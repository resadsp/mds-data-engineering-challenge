from src.data_processing.message_batcher import MessageBatcher
from src.file_processing.file_bucketer import FileBucketer
from src.workers.worker_pool import WorkerPool

def main():
    # Initialize batcher, file bucketer, and worker pool
    batcher = MessageBatcher(batch_interval=5, rate=10)
    bucketer = FileBucketer()
    worker_pool = WorkerPool(num_workers=10)

    worker_pool.create_workers()
    # Simulate some operations (e.g., emit messages, process files)
    batcher.emit_message("Message 1")
    bucketer.add_file(4)  # Add 4MB file to current bucket
    batcher.start_batching()

if __name__ == "__main__":
    main()
