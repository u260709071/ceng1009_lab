import sys
import turtle


# Exercises 1 and 2
#
#
# infile = open("studentdata.txt", "r")
#
# for line in infile:
#     values = line.split()
#     name = values[0]
#     scores = values[1:]
#
#
#     total = 0
#     for score in scores:
#         total = total + int(score)
#
#     average = total / len(scores)
#     print(name, "average:", average, "min:", min(scores), "max:", max(scores))
#
#
# infile.close()


# Exercise 3

# wn = turtle.Screen()
# wn.setup(660,460)
# wn.setworldcoordinates(-260,-260,400,200)
#
# t = turtle.Turtle()
# t.speed(0)
# t.hideturtle()
#
# infile = open('mystery.txt', 'r')
# for line in infile:
#     values = line.split()
#     if len(values) == 0:
#         continue
#     if values[0] == 'UP':
#         t.penup()
#     elif values[0] == 'DOWN':
#         t.pendown()
#     else:
#         x = int(values[0])
#         y = int(values[1])
#         t.goto(x,y)
#
# infile.close()
# wn.exitonclick()



# Exercise 4


# outfile = open('numbers.txt', 'w')
# for i in range(5):
#     num = input("Enter number: " + str(i+1) + ": ")
#     outfile.write(num + "\n")
# outfile.close()
#
# infile = open('numbers.txt', 'r')
# total = 0
# for line in infile:
#     total = total + int(line)
# infile.close()
#
# print("The sum is", total)


# Exercise 5


# infile = open('python_text.txt', 'r')
#
# total = 0
#
# for line in infile:
#     total += line.count('Python')
#
# print(total)


#Exercise 5 Teacher's Way

#
# def countWord(filename, target):
#     count = 0
#     infile = open(filename, 'r')
#     for line in infile:
#         for word in line.split():
#             word = word.strip('.,!;:"()')
#             count += 1
#     infile.close()
#     return count
#
# result = countWord('python_text.txt', 'Python')
# print("Python appears", result, "times")

#  Exercise 6
#
# infile = open('students.txt', 'r')
#
# studentNames = []
#
# for line in infile:
#     name = line.strip()
#     if name != '':
#         studentNames.append(name)
# infile.close()
#
# studentNames.sort()
#
# outfile = open('sorted_students.txt', 'w')
# for i in studentNames:
#     outfile.write(i + "\n")
# outfile.close()
#
# print("Sorted:", studentNames)
# print("Saved to sorted_students.txt")


#  Exercise 7

# def remove_blank_lines(source, destination):
#     infile = open(source, 'r')
#     outfile = open(destination, 'w')
#     kept = 0
#     for line in infile:
#         if line.strip() !="":
#             kept += 1
#             outfile.write(line)
#     infile.close()
#     outfile.close()
#     return kept
#
# lines_kept = remove_blank_lines("messy.txt", "clean.txt")
# print("Kept", lines_kept, "lines. clean.txt now contains:")
# check = open("clean.txt", "r")
# print(check.read)
# check.close()



#Exercise 8


def filter_even(filename):
    with open(filename, "r") as file:
        for line in file:
            for item in line.split():
                number = int(item)
                if number % 2 == 0:
                    print(number)

filter_even("values.txt")

