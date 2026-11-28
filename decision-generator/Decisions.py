from microbit import *
import random
import lcd1602

# breadboard pins
i2c.init(freq=100000, sda=pin20, scl=pin19)
lcd = lcd1602.LCD1602()

answers = [
    "yes",
    "No",
    "Maybe",
    "NO",
    "Rip",
    ":D",
]

while True:
    
    if button_a.is_pressed():
        word=random.choice(answers)
        lcd.clear()
        lcd.puts("Answer", 0, 0)
        sleep(1000)
        lcd.puts(word, 1,0)
    if button_b.is_pressed():
        lcd.clear()
        sleep(500)
        lcd.puts("???", 0,0)
