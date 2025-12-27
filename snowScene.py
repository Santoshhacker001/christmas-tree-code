import turtle

def position(x,y):
    turtle.penup()
    turtle.goto(x,y)
    turtle.pendown()

def star(size,color):
    turtle.color(color)
    turtle.begin_fill()

    for i in range(5):
        turtle.forward(size)
        turtle.right(144)

    turtle.end_fill()

def light(size,color):
    turtle.color(color)
    turtle.begin_fill()

    turtle.circle(size)

    turtle.end_fill()

turtle.Screen()
turtle.setup(1000,1000)
turtle.bgpic('trees.png')

# Begin editing the code below this line ------>
"""position(-316,250)
star(50,'yellow')
position(190,316)
star(50,'yellow')

position(-366,100)
light(15,'blue')
position(170,90)
light(15,'blue')

position(-400,-18)
light(15,'red')
position(140,-95)
light(15,'red')

position(-480,-185)
light(15,'red')
position(50,-300)
light(15,'red')"""
