# Task1
import turtle as t
side = 6
i=0
while i !=side:
    t.forward(120)
    t.left(360/side)
    i = i+1
t.penup()
t.goto(-200,-150)
side=100
i=0
t.pendown()
while i !=side:
    t.forward(10)
    t.left(360/side)
    i = i+1
t.penup()
#Task2
while True:
    num = int(input("integer "))
    dig_sum = 0
    og = num
    while num > 0:
        dig_sum += num % 10
        num //= 10
    print(f"The sum of the digits of {og} is {dig_sum}")
    break
#Task3
