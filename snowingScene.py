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
def write_text(text, x, y, size, color):
    turtle.penup()
    turtle.goto(x, y)
    turtle.color(color)
    turtle.pendown()
    turtle.write(
        text,
        align="center",
        font=("Comic Sans MS", size, "bold")
    )


write_text("Merry Christmas",-20,320,40,"yellow")

position(-316,254)
star(50,'yellow')
position(163,330)
star(100,'yellow')
position(163,200)
star(60,'yellow')


position(100,100)
light(20,'blue')
position(180,70)
light(20,'red')
position(260,70)
light(20,'yellow')
position(330,100)
light(20,'pink')

position(-366,100)
light(15,'blue')
position(-290,100)
light(15,'red')
position(-220,100)
light(15,'orange')


position(-316,154)
star(50,'yellow')
position(-290,50)
star(50,'yellow')
position(180,50)
star(50,'yellow')
position(-350,-200)
star(50,'yellow')
position(-170,-200)
star(50,'yellow')
position(-350,-100)
star(50,'yellow')

position(340,-190)
star(50,'yellow')

position(440,-290)
star(50,'yellow')
position(220,-290)
star(50,'yellow')
position(50,-150)
star(80,'yellow')
position(-70,-290)
star(50,'yellow')

position(50,-80)
light(15,'blue')
position(120,-80)
light(15,'pink')
position(190,-60)
light(15,'orange')
position(260,-80)
light(15,'yellow')
position(330,-60)
light(15,'light blue')
position(390,-80)
light(15,'red')

position(-415,-18)
light(15,'red')
position(-325,-30)
light(15,'orange')
position(-250,-30)
light(15,'pink')
position(-175,-18)
light(15,'yellow')


position(-480,-185)
light(15,'red')
position(-420,-185)
light(15,'yellow')
position(-380,-190)
light(15,'pink')
position(-320,-185)
light(15,'white')
position(-280,-190)
light(15,'blue')
position(-220,-180)
light(15,'red')
position(-180,-190)
light(15,'yellow')
position(-110,-185)
light(15,'pink')


position(-50,-300)
light(15,'red')
position(10,-280)
light(15,'yellow')
position(70,-300)
light(15,'pink')
position(140,-275)
light(15,'white')
position(210,-300)
light(15,'red')
position(280,-280)
light(15,'orange')
position(350,-300)
light(15,'yellow')
position(420,-288)
light(15,'pink')
position(480,-300)
light(15,'red')


#Make it snow, make it snow, make it snow!
turtle.tracer(0)
turtle.addshape("snowFall.gif")
turtle.speed(0)
turtle.shape("snowFall.gif")
turtle.penup()
turtle.goto(0, 500)
turtle.right(90)


while True :
    turtle.update()
    turtle.forward(0.5)
    if turtle.ycor()<-499:
        turtle.goto(0,500)






