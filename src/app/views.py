from flask import Flask, jsonify, render_template, request
from src.data_processing.message_batcher import MessageBatcher

app = Flask(__name__)
batcher = MessageBatcher(batch_interval=5, rate=10, max_batch_size=10)

@app.route('/send_message', methods=['POST'])
def send_message():
    data = request.json
    message = data.get("message")
    if not message:
        return jsonify({"error": "Message is required!"}), 400
    batcher.emit(message)
    return jsonify({"message": "Message received and added to batch."}), 200

@app.route('/stats')
def stats():
    return render_template('stats.html', message_count=batcher.message_count, processed_batches=batcher.processed_batches)

if __name__ == '__main__':
    app.run(debug=True)
