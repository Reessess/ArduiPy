import serial
import time#(Optional)

#port,baudrate,timeout
arduino = serial.Serial(port='COM4', baudrate=9600, timeout=1)

while True:
    action = input(f"Enter Actions(Light On or Light Off): ")
    arduino.write(f"{action}\n".encode())
    time.sleep(1)