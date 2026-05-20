import turtle as t
import random

def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)

    return r, g, b

t.colormode(255)
tim = t.Turtle()
tim.speed("fastest")
tim.width(3)

for _ in range(100):
    distance = random.randint(5,30)
    angle = random.randint(-45, 45)
    tim.color(random_color())
    tim.forward(distance)
    tim.left(angle)


tim.hideturtle()




screen = t.Screen()
screen.exitonclick()