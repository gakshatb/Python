from turtle import *
from colorsys import * 
speed(0) 
bgcolor("black") 
up() 
goto (90, 40) 
down() 
h = 0.07 
for i in range(350):
    color(hsv_to_rgb(h, 1, 1)) 
    h + 0.003 
    forward(120) 
    right(60) 
    lt(90) 
    circle(60, 139) 
    forward (1401) 
hideturtle() 
done()