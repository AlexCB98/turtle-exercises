import turtle as t
import random

def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)

    return r, g, b

def random_position():
    x = random.randint(-300, 300)
    y = random.randint(-250, 250)
    tim.goto(x, y)




tim = t.Turtle()
tim.speed('fastest')
t.bgcolor("black")




tim.hideturtle()

screen = t.Screen()
screen.exitonclick()
