
import RPi.GPIO as GPIO
import time
import os

FAN_PIN = 18              # GPIO pin for the PWM control
PWM_FREQ = 25000          # 25kHz is quiet for many fans

GPIO.setmode(GPIO.BCM)
GPIO.setup(FAN_PIN, GPIO.OUT)
fan_pwm = GPIO.PWM(FAN_PIN, PWM_FREQ)
fan_pwm.start(0)          # Start with fan off

def get_temp():
    # For Raspberry Pi, read CPU temperature
    return float(open("/sys/class/thermal/thermal_zone0/temp").read()) / 1000

try:
    while True:
        temp = get_temp()
        # Example: Map 40°C-80°C to 0-100% fan speed
        speed = max(0, min(100, (temp - 40)*2.5))
        fan_pwm.ChangeDutyCycle(speed)
        time.sleep(5)
except KeyboardInterrupt:
    pass
finally:
    fan_pwm.stop()
    GPIO.cleanup()
