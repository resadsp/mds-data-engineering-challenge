from abc import ABC, abstractmethod

class FilePackingStrategy(ABC):
    """
    Abstract class to define different file packing strategies.
    """
    @abstractmethod
    def pack(self, files, max_size):
        pass


class SimpleFilePacking(FilePackingStrategy):
    """
    Simple packing strategy that adds files until the bucket size is full.
    """
    def pack(self, files, max_size):
        current_size = 0
        bucket = []
        for file_size in files:
            if current_size + file_size > max_size:
                break
            bucket.append(file_size)
            current_size += file_size
        return bucket


class FileBucketer:
    def __init__(self, packing_strategy: FilePackingStrategy, bucket_size: int = 10):
        self.bucket_size = bucket_size
        self.packing_strategy = packing_strategy
        self.files = []

    def add_file(self, file_size: int):
        """
        Add a file and try to pack it according to the strategy.
        """
        self.files.append(file_size)
        bucket = self.packing_strategy.pack(self.files, self.bucket_size)
        if sum(bucket) >= self.bucket_size:
            self.send_to_workers(bucket)
            self.files = []

    def send_to_workers(self, bucket):
        """
        Simulate sending the packed bucket to workers.
        """
        print(f"Sending bucket {bucket} to workers.")
