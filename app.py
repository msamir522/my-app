from flask import Flask, render_template, jsonify
from datetime import datetime, timezone
app = Flask(__name__)
@app.route('/')
def index():
    return render_template('index.html')
@app.route('/api/health')
def health():
    return jsonify(status='ok', time=datetime.now(timezone.utc).isoformat())
if __name__ == '__main__':
    app.run(host='127.0.0.1', port=8000)
