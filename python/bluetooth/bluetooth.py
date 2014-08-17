__author__ = 'noelnv'

import serial
import time

PORT = '/dev/tty.RandomBot-DevB'
USB_BAUD = 9600
USB_TIMEOUT = 5

ser = serial.Serial(PORT, USB_BAUD, timeout=USB_TIMEOUT)

while True:
    print ser.readline()

