from src.data_processing.message_batcher import MessageBatcher
import time

def test_message_batcher():
    # Inicijalizacija batchera sa intervalom 1 minut i maksimalnom veličinom batcha 3
    batcher = MessageBatcher(batch_interval=1, rate=10, max_batch_size=3)
    
    # Emitovanje poruka
    batcher.emit("Message 1")
    batcher.emit("Message 2")
    batcher.emit("Message 3")
    
    # Provera da li su poruke dodate u batch
    assert len(batcher.batch) == 3, "Poruke nisu dodate u batch kako treba."

    # Simulacija procesiranja batcha
    batcher.process_batch()
    assert len(batcher.batch) == 0, "Batch nije pravilno procesiran."

    # Emitovanje nove poruke nakon što je batch procesuiran
    batcher.emit("Message 4")
    batcher.emit("Message 5")
    
    # Provera da li su nove poruke dodate u novi batch
    assert len(batcher.batch) == 2, "Poruke nisu dodate u novi batch nakon procesiranja."

    # Simulacija procesiranja novog batcha
    batcher.process_batch()
    assert len(batcher.batch) == 0, "Novi batch nije procesuiran pravilno."

def test_batch_max_size():
    # Test za proveru maksimalne veličine batcha
    batcher = MessageBatcher(batch_interval=1, rate=10, max_batch_size=3)
    
    # Emitovanje više poruka nego što je maksimalna veličina batcha
    batcher.emit("Message 1")
    batcher.emit("Message 2")
    batcher.emit("Message 3")
    batcher.emit("Message 4")
    
    # Provera da li je batch procesuiran kada je dostigao maksimalnu veličinu
    assert len(batcher.batch) == 1, "Batch nije procesuiran kada je dostigao maksimalnu veličinu."
