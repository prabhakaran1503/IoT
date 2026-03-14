import Adafruit_DHT
import time

sensor = Adafruit_DHT.DHT11
pin = 4

print("Temperature Monitoring Started")

while True:
    humidity, temperature = Adafruit_DHT.read_retry(sensor, pin)

    if humidity is not None and temperature is not None:
        print(f"Temperature: {temperature}°C  Humidity: {humidity}%")
    else:
        print("Sensor error")

    time.sleep(2)