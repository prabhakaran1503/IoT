from flask import Flask
import RPi.GPIO as GPIO

LED = 18

GPIO.setmode(GPIO.BCM)
GPIO.setup(LED, GPIO.OUT)

app = Flask(__name__)

@app.route("/")
def home():
    return "IoT LED Control"

@app.route("/on")
def led_on():
    GPIO.output(LED, True)
    return "LED ON"

@app.route("/off")
def led_off():
    GPIO.output(LED, False)
    return "LED OFF"

app.run(host="0.0.0.0", port=5000)