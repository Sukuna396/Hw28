import turtle
t = turtle.Turtle()
#  Square
for i in range(4):
    t.forward(50)
    t.left(90)
t.penup()
t.goto(100, 0)
t.pendown()
#Rectangle
for i in range(2):
    t.forward(100)
    t.left(90)
    t.forward(50)
    t.left(90)

turtle.done()