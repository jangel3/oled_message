import time
import socket
import os
from luma.core.interface.serial import i2c
from luma.oled.device import ssd1306
from luma.core.render import canvas

# Initialize display
serial = i2c(port=1, address=0x3C)
device = ssd1306(serial, width=128, height=32)

def get_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(('8.8.8.8', 1))
        IP = s.getsockname()[0]
    except Exception:
        IP = 'No Network'
    finally:
        s.close()
    return IP

def get_temp():
    # Reads the CPU temperature in milli-degrees Celsius
    with open("/sys/class/thermal/thermal_zone0/temp", "r") as f:
        temp = int(f.read()) / 1000.0
    return f"{temp:.1f}'C"

try:
    print("Displaying stats... Press Ctrl+C to stop.")
    while True:
        with canvas(device) as draw:
            # Line 1: IP Address
            draw.text((0, 0), f"IP: {get_ip()}", fill="white")
            # Line 2: CPU Temp
            draw.text((0, 16), f"TEMP: {get_temp()}", fill="white")
        
        time.sleep(5) # Update every 5 seconds
except KeyboardInterrupt:
    print("\nStopped.")
