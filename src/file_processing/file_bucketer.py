class FileBucketer:
    """
    Class to handle file bucketing where small files are packed into larger
    buckets of 10MB each before being sent for processing.
    """
    def __init__(self, bucket_size: int = 10):
        """
        Initializes the file bucketing system.
        :param bucket_size: The maximum size of each bucket (10MB by default).
        """
        self.bucket_size = bucket_size  # 10MB by default
        self.current_bucket = []
        self.current_bucket_size = 0
    
    def add_file(self, file_size: int):
        """
        Adds a file to the current bucket. If the bucket is full, it is sent to the worker.
        :param file_size: Size of the file to be added.
        """
        if self.current_bucket_size + file_size > self.bucket_size:
            self.send_to_workers()
            self.start_new_bucket()
        
        self.current_bucket.append(file_size)
        self.current_bucket_size += file_size
    
    def send_to_workers(self):
        """
        Simulates sending the current bucket to workers for processing.
        """
        print(f"Sending {self.current_bucket} to workers.")
    
    def start_new_bucket(self):
        """
        Starts a new bucket for file packing.
        """
        self.current_bucket = []
        self.current_bucket_size = 0
