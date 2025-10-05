# app.py
from flask import Flask, render_template, redirect, url_for
import paho.mqtt.publish as publish

app = Flask(__name__)

BROKER = "broker.hivemq.com"
TOPIC = "wokwi/esp32/led"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/led/on")
def led_on():
    publish.single(TOPIC, "on", hostname=BROKER)
    return redirect(url_for('home'))

@app.route("/led/off")
def led_off():
    publish.single(TOPIC, "off", hostname=BROKER)
    return redirect(url_for('home'))

if __name__ == "__main__":
    app.run(debug=True)
