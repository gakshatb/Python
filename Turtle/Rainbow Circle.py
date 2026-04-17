import turtle
import colorsys
t = turtle.Turtle()
s = turtle.Screen()
s.bgcolor('black')
t.speed(0.5)
n = 36
h = 0
for i in range(80):
  h += 1/n
  t.color(colorsys.hsv_to_rgb(h, 1, 0.5))
  t.left(5)
  for j in range(5):
    t.forward(250)
    t.left(144)