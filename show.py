s = 100
import turtle as t
from Collatz import collatz as c
from rainbow import rainbow_color as r
for i in [1]:
    setting = (-500 , -350)
    t.speed(0)
    t.colormode(255)
    t.bgcolor("black")
    # t.up()
    t.goto(setting)
    t.color("yellow")
    t.write(f"{0}", align="right", font=("Arial", 10, "normal"))
    for j in range(14):
        t.sety(t.ycor() + 50)
        t.write(f"{(j + 1) * 100 / s}", align="right", font=("Arial", 10, "normal"))
        t.setx(t.xcor() + 5)
        t.setx(t.xcor() - 5)
    t.goto(setting)
    for k in range(20):
        t.setx(t.xcor() + 50)
        t.penup()
        t.sety(t.ycor() - 20)
        t.write(f"{(k + 1) * 50 / s}", align="center", font=("Arial", 10, "normal"))
        t.sety(t.ycor() + 20)
        t.pendown()
        t.sety(t.ycor() + 5)
        t.sety(t.ycor() - 5)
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
    while x != 1:
        x = c(x)
        t.goto(t.xcor() + s , x * s / 2 - 350)


t.mainloop()