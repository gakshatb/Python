from turtle import * 
from colorsys import * 
speed(0) 
bgcolor("black") 
up() 
goto (90,40) 
down() 
colors = ["gold", "white"] 
for i in range(600): 
    color(colors [i % 2]) 
    forward(i - 20) 
    right(50) 
    lt(90) 
    circle (40, 139) 
forward (1401) 
hideturtle() 
done()