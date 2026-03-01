import smbus2

def scan_i2c_bus():
  # Raspberry Pi 400 uses I2C bus 1
  bus = smbus2.SMBus(1)
  print("Scanning I2C bus 1 for devices...")
  
  found_devices = []
  # I2C addresses range from 0x03 to 0x77
  for address in range(0x03, 0x78):
    try:
      # Try o read a single byte from the address
      bus.read_byte(address)
      found_devices.append(hex(address))
    except OSError:
      # No device found at this address
      pass

  if found_devices:
    print(f"Devices found at: {','.join(found_devices)}")
    if "0x3c" in found_devices:
      print("Success: Your .91\" OLED (0x3C) was detected!")
    else:
      print("Device detected, but it doesn't match the standard OLED address (0x3C).")
  else:
    print("No I2C devices found. Check your wiring and ensure I2C is enabled in raspi-config.")

if __name__ == "__main__":
  scan_i2c_bus()

