from turtle import * 
setposition(-60, 0) 
speed(1000) 
bgcolor("black") 
pensize(1) 
colors = ["gold", "white"] 
for i in range(200): 
    color(colors[i % 2]) 
    rt(i) 
    circle(100, i) 
    up() 
    fd(i + 50) 
    rt(90) 
    down() 
    lt(18) 
    fd(i - 65) 
hideturtle()
done()