from microbit import *

#lights
red = pin0
yellow = pin1
green = pin2

#magnet
s=pin8

while True:
    if button_a.is_pressed():
        yellow.write_digital(0)
        green.write_digital(1)
        red.write_digital(0)
        sleep(500)
        s.write_digital(1)
    elif button_b.is_pressed():
        yellow.write_digital(0)
        green.write_digital(0)
        red.write_digital(1)
        sleep(500)
        s.write_digital(0)
    else:
        yellow.write_digital(1)
        green.write_digital(0)
        red.write_digital(0)
        
