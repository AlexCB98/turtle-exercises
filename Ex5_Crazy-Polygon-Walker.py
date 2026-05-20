import turtle as t
import random

def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)

    return r, g, b

t.colormode(255)


tim = t.Turtle()
tim.speed('fastest')


for _ in range(100):
    sides = random.randint(3, 12)
    angle = 360 / sides
    tim.penup()
    x = random.randint(-300, 300)
    y = random.randint(-250, 250)
    tim.goto(x, y)
    tim.color(random_color())
    tim.begin_fill()
    size = random.randint(20, 50)
    for _ in range(sides):
        tim.pendown()
        tim.forward(size)
        tim.left(angle)
    tim.end_fill()




tim.hideturtle()

screen = t.Screen()
screen.exitonclick()