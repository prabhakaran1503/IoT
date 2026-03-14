import RPi.GPIO as GPIO
import time

LED = 18
BUTTON = 17

GPIO.setmode(GPIO.BCM)
GPIO.setup(LED, GPIO.OUT)
GPIO.setup(BUTTON, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)

print("Press button to control LED")

try:
    while True:
        if GPIO.input(BUTTON) == GPIO.HIGH:
            GPIO.output(LED, GPIO.HIGH)
            print("LED ON")
        else:
            GPIO.output(LED, GPIO.LOW)
            print("LED OFF")
        time.sleep(0.2)

except KeyboardInterrupt:
    GPIO.cleanup()