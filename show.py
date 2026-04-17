s = 1

c = True
clear = False

while c:
    prompt = input("Do you want clear? (y/n) >>> ")
    if prompt.lower() in ["y" , "yes" , "true"]:
        clear = True
        c = False
    elif prompt.lower() in ["n" , "no" , "false"]:
        clear = False
        c = False
    else:
        print("Invalid input. Please enter \"y\" or \"n\".")
        

import turtle as t
from Collatz import collatz as c
from rainbow import rainbow_color as r
for i in ["setting background"]:
    seter = t.Turtle()
    seter.hideturtle()
    setting = (-500 , -350)
    seter.speed(0)
    t.speed(0)
    t.colormode(255)
    t.bgcolor("black")
    # t.up()
    seter.goto(setting)
    seter.color("yellow")
    seter.write(f"{0}", align="right", font=("Arial", 10, "normal"))
    for j in range(14):
        seter.sety(seter.ycor() + 50)
        seter.write(f"{(j + 1) * 100 / s}", align="right", font=("Arial", 10, "normal"))
        seter.setx(seter.xcor() + 5)
        seter.setx(seter.xcor() - 5)
    seter.goto(setting)
    for k in range(20):
        seter.setx(seter.xcor() + 50)
        seter.penup()
        seter.sety(seter.ycor() - 20)
        seter.write(f"{(k + 1) * 50 / s}", align="center", font=("Arial", 10, "normal"))
        seter.sety(seter.ycor() + 20)
        seter.pendown()
        seter.sety(seter.ycor() + 5)
        seter.sety(seter.ycor() - 5)
    t.penup()
    t.goto(setting)
    t.pendown()
    t.pensize(1)


for start in range(1 , int(1400 / s + 1)):
    t.color(r(start , speed = s / 1000))
    t.up()
    t.goto(-500 , -350 + start * s / 2)
    t.down()
    x = start
    if clear:
        t.clear()
    while x != 1:
        x = c(x)
        t.goto(t.xcor() + s , x * s / 2 - 350)


t.mainloop()