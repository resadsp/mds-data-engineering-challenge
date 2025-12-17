from src.file_processing.file_bucketer import FileBucketer, SimpleFilePacking

def test_file_bucketing():
    packing_strategy = SimpleFilePacking()
    bucketer = FileBucketer(packing_strategy, bucket_size=10)
    
    # Add files to the bucket
    bucketer.add_file(4)  # 4MB
    bucketer.add_file(5)  # 5MB
    bucketer.add_file(3)  # 3MB

    # Ensure that bucket size is respected
    assert sum(bucketer.files) == 9, "Bucket size exceeded."
