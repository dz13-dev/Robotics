from microbit import  *
#lcd
import lcd1602
i2c.init(freq=100000, sda=pin20, scl=pin19)
lcd = lcd1602.LCD1602()

#sonar
from machine import time_pulse_us
micros = time_pulse_us(pin2, 1)
trig = pin1
echo = pin2

import utime

while True: 
    if button_a.is_pressed():
        #sonar
        trig.write_digital(1)
        utime.sleep_us(2)
        trig.write_digital(0)
        micros = time_pulse_us(echo, 1)
        t_echo = micros / 1000000
        dist_cm = (t_echo/2) * 34300
        #display on lcd
        lcd.clear()
        lcd.puts("distance:",0,0)
        lcd.puts(str(round(dist_cm)) + "cm", 1,0)
        sleep(500)
