from flask import Flask, render_template, jsonify
import random
import time
import board
import adafruit_emc2101

i2c = board.I2C();
emc = adafruit_emc2101.EMC2101(i2c)
app = Flask(__name__)

def get_temperature():
    return emc.internal_temperature 

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/status")
def status():
    data = {
        "temperature": get_temperature(),
        "timestamp": time.time()
    }
    return jsonify(data)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=False)  