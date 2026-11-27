import turtle


# Exercise 1

# def fizz_buzz(n):
#     for i in range(1, n+1):
#         if i % 3 == 0 and i % 5 == 0:
#             print("FizzBuzz")
#         elif i % 3 == 0:
#             print("Fizz")
#         elif i % 5 == 0:
#             print("Buzz")
#         else:
#             print(i)
#
#
# fizz_buzz(16)
#



# Exercise 2

# def digit_sum(n):
#     sum = 0
#     while n > 0:
#         print(n)
#         sum = sum + n % 10
#         n = n // 10
#     return sum
#
#
# print(digit_sum(1246))


# Exercise 3

# def alternate_case(s):
#     result = ""
#     for i in range (len(s)):
#         if i % 2 == 0:
#             result = result + s[i].upper()
#         else:
#             result = result + s[i].lower()
#     return result
#
# print(alternate_case("Hello World"))
#
#
#

# Exercise 4

# def draw_polygon(t, sides, length):
#     for i in range(sides):
#         t.forward(length)
#         t.left(360/sides)
#
#
# screen = turtle.Screen()
# axle = turtle.Turtle()
# screen.bgcolor("lightgreen")
# axle.pensize(3)
#
#
# gons = [3, 4, 5]
# colors = ['red', 'yellow', 'blue']
#
#
# for i in range(3):
#     axle.penup()
#     axle.goto(-150 + i * 120, -30)
#     axle.pendown()
#     axle.color(colors[i])
#     draw_polygon(axle, gons[i], 60)
#
#
# screen.exitonclick()



# Exercise 5

# def filled_square(t, size, color):
#     t.color(color)
#     t.pencolor("black")
#     t.begin_fill()
#     for i in range(4):
#         t.fd(size)
#         t.left(90)
#     t.end_fill()
#
#
# screen = turtle.Screen()
# screen.bgcolor("lightgreen")
# totle = turtle.Turtle()
# totle.penup()
# totle.goto(-165,-25)
# totle.pendown()
#
#
# for i in range(5):
#     if i % 2 == 0:
#         color = "red"
#     else:
#         color = "blue"
#
#     filled_square(totle, 60, color)
#     totle.penup()
#     totle.fd(120)
#     totle.pendown()
#
# screen.exitonclick()


#Exercise 6

# screen = turtle.Screen()
# screen.bgcolor("lightgreen")
#
# andrew = turtle.Turtle()
# andrew.pensize(2)
# andrew.speed(0)
#
# def drawSquare(t):
#     for i in range(4):
#         t.fd(80)
#         t.lt(90)
#
# for i in range(12):
#     drawSquare(andrew)
#     andrew.lt(360/12)
#
# screen.exitonclick()
#


#Exercise 7
#Will fix at home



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
    if i % 2 == 0:
        filled = True
    else:
        filled = False

    drawSquare(pawn, filled)
    pawn.fd(40)
    if i % 6 == 0 and i > 4:
        start = start + 40
        pawn.penup()
        pawn.goto(-120, start)
        pawn.pendown()




screen.exitonclick()