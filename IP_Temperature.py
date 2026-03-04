import time
import socket
import os
import psutil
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
    return f"TEMP: {temp:.1f}'C"

def get_memory():
    mem = psutil.virtual_memory()
    used = mem.used / 1024 / 1024
    total = mem.total / 1024 / 1024
    return f"MEM: {used:.0f} / {total:.0f} MB"

try:
    print("Displaying stats. . . Press Ctrl+C to stop.")
    
    # Initialize a timer
    start_time = time.monotonic()
    
    while True:
        # Determine which message to show based on time elapsed
        elapsed_time = time.monotonic() - start_time
        if elapsed_time < 10:
            # Show CPU Temp for the first 10 seconds
            line2_text = get_temp()
        else:
            # Show Memory Usage for the next 10 seconds, then reset
            line2_text = get_memory()
            if elapsed_time >= 20: # Reset timer every 20 seconds total (10 for each message)
                start_time = time.monotonic()
                
        with canvas(device) as draw:
            # Line 1: IP Address (always shown)
            draw.text((0, 0), f"IP: {get_ip()}", fill="white")
            # Line 2: Alternating message
            draw.text((0, 16), line2_text, fill="white")
        
        # A small sleep prevents the loop from consuming 100% CPU
        # The actual update frequency is now much faster, but the *content* changes every 10s
        time.sleep(0.5) 

except KeyboardInterrupt:
    print("\nStopped.")
