import turtle as t
import random

def random_color():
    colors = ["white", "yellow", "gold", "light blue", "cyan"]
    r_color = random.choice(colors)

    return r_color

def star():
    dim = random.randint(10,30)
    for _ in range(5):
        tim.forward(dim)
        tim.right(144)

def random_position():
    x = random.randint(-300, 300)
    y = random.randint(-250, 250)
    tim.goto(x, y)

def star_5():
    tim.penup()
    random_position()
    tim.begin_fill()
    tim.color(random_color())
    star()
    tim.end_fill()

def star_dot():
    tim.penup()
    random_position()
    rnd_dimension = random.randint(1, 5)
    tim.dot(rnd_dimension, random_color())


tim = t.Turtle()
tim.speed('fastest')
t.bgcolor("black")

for _ in range(200):
    star_5()
    star_dot()



tim.hideturtle()

screen = t.Screen()
screen.exitonclick()