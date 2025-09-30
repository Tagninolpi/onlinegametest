from flask import Flask, render_template
from flask_socketio import SocketIO, emit

app = Flask(__name__)
socketio = SocketIO(app)

@app.route('/')
def index():
    return render_template("index.html")

@socketio.on("button_click")
def handle_click(data):
    print(f"Received: {data}")
    emit("update", data, broadcast=True)  # send to ALL clients

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    # must use eventlet or gevent for WebSockets
    socketio.run(app, host="0.0.0.0", port=port)
