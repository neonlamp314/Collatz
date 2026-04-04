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
    for j in range(13):
        t.write(f"{(j) * 50}", align="right", font=("Arial", 10, "normal"))
        t.sety(t.ycor() + 50)
    t.goto(setting)
    for k in range(15):
        t.setx(t.xcor() + 50)
        t.penup()
        t.sety(t.ycor() - 20)
        t.write(f"{(k + 1) * 50}", align="center", font=("Arial", 10, "normal"))
        t.sety(t.ycor() + 20)
        t.pendown()
    t.penup()
    t.goto(setting)
    t.pendown()
    t.pensize(1)


for start in range(1 , 750 + 1):
    t.color(r(start))
    t.up()
    t.goto(setting)
    t.down()
    x = start
    while x != 1:
        x = c(x)
        t.goto(t.xcor() + 1 , x - 350)


t.mainloop()