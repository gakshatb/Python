from turtle import *
import colorsys
tracer(100)
bgcolor("black")
h = 0.7
c = colorsys.hsv_to_rgb(h, 1, 1)
hideturtle()
pensize(4)
for _ in range(4000):
    fillcolor(colorsys.hsv_to_rgb(h, 1, 1))
    h += 0.004
    begin_fill()
    fd(50)
    right(20)
    fd(40)
    right(9)
    end_fill()
    goto(0, 0)