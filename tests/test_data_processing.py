from src.data_processing.message_batcher import MessageBatcher

def test_message_batcher():
    batcher = MessageBatcher(batch_interval=5, rate=10)
    
    # Emit some messages
    batcher.emit_message("Message 1")
    batcher.emit_message("Message 2")
    
    # Ensure messages are added to the batch
    assert len(batcher.batch) == 2, "Messages are not added to the batch correctly."
