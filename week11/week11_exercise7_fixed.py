import turtle



def drawSquare(t, fill):
    if fill == True:
        t.begin_fill()
    for i in range(4):
        t.fd(40)
        t.lt(90)
    if fill == True:
        t.end_fill()


screen = turtle.Screen()
screen.bgcolor("lightgreen")

pawn = turtle.Turtle()
pawn.speed(0)
pawn.penup()
pawn.goto(-120, -120)
pawn.pendown()

start = -120
for i in range(1,37):
    if i<7 or 12<i<19 or 24<i<31:
        if i % 2 == 0:
            filled = True
        else:
            filled = False
    else:
        if i % 2 == 0:
            filled = False
        else:
            filled = True

    drawSquare(pawn, filled)
    pawn.fd(40)
    if i % 6 == 0 and i > 4:
        start = start + 40
        pawn.penup()
        pawn.goto(-120, start)
        pawn.pendown()




screen.exitonclick()