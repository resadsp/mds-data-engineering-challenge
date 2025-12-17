# tests/test_data_processing.py

from src.data_processing.message_batcher import MessageBatcher
from unittest.mock import patch
import pytest

def test_message_batcher_emit_message():
    message_batcher = MessageBatcher(batch_interval=5, rate=10)
    
    # Mock time.sleep to avoid actual delays
    with patch('time.sleep', return_value=None):
        message_batcher.emit_message()  # Ensure that no error occurs
        
    # Test that the queue has received a message
    assert not message_batcher.queue.empty(), "Message was not added to the queue"
