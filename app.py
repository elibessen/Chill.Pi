from flask import Flask, render_template, jsonify
import random
import time
import emc2101

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/status")
def status():
    data = {
        "temperature": emc2101.get_temperature(),
        "timestamp": time.time()
    }
    return jsonify(data)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=False)  