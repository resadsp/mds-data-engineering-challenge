# src/file_processing/file_processor.py

import random
import time

class FileProcessor:
    """
    This class simulates the gathering and processing of files. Files are grouped
    into buckets of a defined size before being sent to the worker pool for processing.
    """

    def __init__(self, bucket_size: int):
        """
        Initializes the file processor with a defined bucket size.
        
        :param bucket_size: Size of the file buckets (in MB, default 10MB)
        """
        self.bucket_size = bucket_size
        self.files_queue = []  # Queue for files to be processed

    def gather_files(self):
        """
        Simulates the collection of files with exponentially distributed sizes.
        Files are added to the queue for processing.
        """
        while True:
            # Simulate file size using exponential distribution
            file_size = random.expovariate(1 / 5.0)  # File size in MB
            file = {'size': file_size, 'content': f"File of size {file_size}MB"}
            self.files_queue.append(file)  # Add the file to the queue
            time.sleep(random.uniform(0.1, 1.0))  # Sleep to simulate delay in file gathering

    def process_files(self):
        """
        This method processes files by grouping them into buckets.
        Once a bucket reaches the size limit, it is sent for processing.
        """
        bucket = []
        current_size = 0

        while self.files_queue:
            file = self.files_queue.pop(0)  # Get the first file in the queue
            if current_size + file['size'] > self.bucket_size:
                # If the bucket size is exceeded, process the current bucket
                print(f"Sending bucket of size {current_size}MB")
                bucket.clear()  # Reset the bucket after processing
                current_size = 0
            else:
                bucket.append(file)  # Add the file to the current bucket
                current_size += file['size']
