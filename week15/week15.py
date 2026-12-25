# Exercise 1

# def divide(a, b):
#     try:
#         print("Başlıyor")
#         result = a / b
#         print("Sonuç:", result)
#     except ZeroDivisionError:
#         print("Division by zero")
#     print("Program finished")
#
# divide(10, 4)
# divide(5, 0)



# Exercise 2

# def readposint():
#     while True:
#         text = input("Enter a positive integer: ")
#         try:
#             n = int(text)
#             if n > 0:
#                 return n
#             else:
#                 print("This number is not positive")
#         except ValueError:
#             print(text, "is not an integer")
#
# number = readposint()
# print("Your number is ", number)



# Exercise 3

# def calculate(text):
#     parts = text.split()
#     if len(parts) != 3:
#         return "Wrong expression"
#     op = parts[1]
#     try:
#         a = float(parts[0])
#         b = float(parts[2])
#         if op == "+":
#             return a + b
#         elif op == "-":
#             return a - b
#         elif op == "*":
#             return a * b
#         elif op == "/":
#             return a / b
#         else:
#             return "Wrong operator"
#     except ValueError:
#         return "its not a number"
#     except ZeroDivisionError:
#         return "You cannot divide by zero"
#
#
# while True:
#     text = input("Operation(to quit press q): ")
#     if text == "q":
#         break
#     print(calculate(text))



# Exercise 4

# def process(data, index):
#     try:
#         value = data[index]
#         result = 100 / value
#     except IndexError:
#         print("Index out of range")
#     except ZeroDivisionError:
#         print("You can't divide by zero")
#     else:
#         print("Result:", result)
#     finally:
#         print("Closing")
#
# nums = [4, 0, 5]
# process(nums, 0)
# process(nums, 1)
# process(nums, 7)


# Exercise 5

prices = {"elma": 10, "muz": 15, "armut": 20}
cart = {"elma": "3", "muz": "iki", "kiraz": "2", "armut": "1"}

def totalCost(prices, cart):
    total = 0
    for item in cart:
        try:
            quantity = int(cart[item])
            total += prices[item] * quantity
        except ValueError:
            print("It's invalid for item", item)
            except KeyError:
            print("There is no any", item)
    return total

print("Total cost is", totalCost(prices, cart))



