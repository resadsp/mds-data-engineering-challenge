# src/main.py

from src.data_processing.message_batcher import MessageBatcher
from src.file_processing.file_processor import FileProcessor
from src.workers.worker_pool import WorkerPool

def main():
    """
    Main entry point for starting the system. Initializes components for message batching,
    file processing, and starts the worker pool for processing.
    """
    # Initialize the MessageBatcher with parameters: batch interval (in minutes) and rate (messages per minute)
    message_batcher = MessageBatcher(batch_interval=5, rate=10)

    # Initialize the FileProcessor with the bucket size (10MB for this case)
    file_processor = FileProcessor(bucket_size=10)

    # Initialize the WorkerPool with 10 threads to process the batches and files concurrently
    worker_pool = WorkerPool(num_workers=10)

    # Start the processing tasks
    worker_pool.start_processing(message_batcher, file_processor)

if __name__ == "__main__":
    main()
