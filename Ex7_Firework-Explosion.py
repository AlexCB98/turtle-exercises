import turtle as t
import random


tim = t.Turtle()
tim.speed('fastest')
t.bgcolor("black")
t.colormode(255)

def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)

    return r, g, b

def random_position():
    x = random.randint(-300, 300)
    y = random.randint(-250, 250)
    tim.goto(x, y)


def color_rocket():
    tim.color(random_color())
    tim.left(90)
    tim.forward(100)
    tim.penup()
    tim.forward(10)
    tim.pendown()
    tim.dot(5)

color_rocket()







tim.hideturtle()

screen = t.Screen()
screen.exitonclick()
