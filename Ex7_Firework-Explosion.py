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
    tim.penup()
    x = random.randint(-300, 300)
    y = random.randint(-250, 250)
    tim.goto(x, y)
    tim.setheading(90)
    tim.pendown()


def color_rocket():
    tim.color('gold')
    tim.forward(100)
    tim.penup()
    tim.forward(10)
    tim.pendown()
    tim.dot(5, random_color())


def color_explosion():
    for _ in range(15):

        tim.setheading(random.randint(0, 360))
        move = random.randint(20, 60)

        tim.color(random_color())
        tim.forward(move)
        tim.dot(5, random_color())

        tim.penup()
        tim.backward(move)
        tim.pendown()


for _ in range(15):
    random_position()
    color_rocket()
    color_explosion()



tim.hideturtle()

screen = t.Screen()
screen.exitonclick()
