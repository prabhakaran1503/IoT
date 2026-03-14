import RPi.GPIO as GPIO
import time

PIR = 17

GPIO.setmode(GPIO.BCM)
GPIO.setup(PIR, GPIO.IN)

print("Motion Detection Started")

try:
    while True:
        if GPIO.input(PIR):
            print("⚠ Motion Detected!")
            time.sleep(2)
        else:
            print("No motion")
        time.sleep(1)

except KeyboardInterrupt:
    GPIO.cleanup()