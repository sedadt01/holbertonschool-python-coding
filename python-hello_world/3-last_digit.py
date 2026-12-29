#!/usr/bin/python3
import random

number = random.randint(-10000, 10000)
last_digit = abs(number) % 10

if number < 0:
    last_digit = -last_digit

if last_digit > 5:
    outcome = "is greater than 5"
elif last_digit == 0:
    outcome = "is 0"
else:
    outcome = "is less than 6 and not 0"

print("Last digit of {} is {} and {}".format(number, last_digit, outcome))
