from src.file_processing.file_bucketer import FileBucketer

def test_file_bucketing():
    bucketer = FileBucketer(bucket_size=10)
    
    # Add files to the bucket
    bucketer.add_file(4)  # 4MB
    bucketer.add_file(5)  # 5MB
    bucketer.add_file(3)  # 3MB
    
    # Ensure that bucket size is respected
    assert bucketer.current_bucket_size == 9, "Bucket size exceeded."
