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
tim.penup()
tim.goto(-300, -250)
tim.pendown()
tim.width(3)

for _ in range(20):
    tim.color(random_color())
    tim.forward(50)
    tim.left(90)
    tim.forward(30)
    tim.right(90)


tim.hideturtle()






screen = t.Screen()
screen.exitonclick()