from luma.core.interface.serial import i2c
from luma.oled.device import ssd1306
from luma.core.render import canvas
import time

serial = i2c(port=1, address=0x3C)
device = ssd1306(serial, width=128, height=32)

with canvas(device) as draw:
    draw.rectangle(device.bounding_box, outline="white", fill="black")
    draw.text((30, 10), "Hello World!", fill="white")

# Keep the script alive so the screen stays on
try:
    print("Holding display... Press Ctrl+C to exit.")
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("Script stopped.")
