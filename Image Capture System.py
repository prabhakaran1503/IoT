from picamera import PiCamera
from time import sleep

camera = PiCamera()

print("Camera Starting")

camera.start_preview()
sleep(2)

camera.capture("photo.jpg")

camera.stop_preview()

print("Image saved as photo.jpg")