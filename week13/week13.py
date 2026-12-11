# ages = {"Ayşe": 20, "Mahmut": 19, "Ali": 25, "Can": 30}
#
# # print(ages.keys())
# # print(ages.values())
#
# for key, value in ages.items():
#     print(key, value)
#
# # print(ages["Ayşe"])
#
# ages["İsmail"] = 40
# # print(ages)
#
# del ages["Mahmut"]
# # print(ages)
#
# print("Mahmut" in ages)
# print("İsmail" in ages)
#



# fruits = ["elma", "armut", "elma", "muz",
#           "çilek", "kivi", "muz", "elma"]
#
# counts = {}
# for fruit in fruits:
#     if fruit in counts:
#         counts[fruit] += 1
#     else:
#         counts[fruit] = 1
#
# print(counts)
#
#


# Exercise 1


# def letterTable(text):
#     alphabet = "abcçdefghıijklmnoöpqrstuüvwxyz"
#     count = {}
#     for ch in text.lower():
#         if ch in alphabet:
#             if ch in count:
#                 count[ch] += 1
#             else:
#                 count[ch] = 1
#     for letter in sorted(count):
#         print(letter, count[letter])
#
#
# text = input("Gimme a sentence: ")
#
# letterTable(text)


# Exercise 2
#
# def add_fruit(inventory, fruit, quantity = 0):
#     if fruit in inventory:
#         inventory[fruit] += quantity
#     else:
#         inventory[fruit] = quantity
#
# new_inventory = {}
# add_fruit(new_inventory, "strawberries", 10)
# print(new_inventory)
#
# add_fruit(new_inventory, "strawberries", 5)
# add_fruit(new_inventory, "bananas")
# print(new_inventory)




# Exercise 3

# def translator(sentence):
#     pirate = {"sir": "matey",
#               "hotel": "fleabag inn",
#               "student": "swabbie",
#               "boy": "matey",
#               "madam": "proud beauty",
#               "professor": "foul blaggart",
#               "hello": "avast",
#               "students": "swabbies"
#               }
#
#     result = []
#     for word in sentence.split():
#         if word in pirate:
#             result.append(pirate[word])
#         else:
#             result.append(word)
#     return " ".join(result)
#
#
# print(translator("hello there students"))


# Exercise 4

# def average(scores):
#     sum = 0
#     for i in scores:
#         sum += i
#     avg = sum/len(scores)
#     return avg
#
# def reportCard(grades):
#     for i in grades:
#         print(i, round(average(grades[i]), 1), getGrade(average(grades[i])))
#
# def getGrade(mark):
#     if mark >= 90:
#         return "A"
#     elif mark >= 80:
#         return "B"
#     elif mark >= 70:
#         return "C"
#     elif mark >= 60:
#         return "D"
#     else:
#         return "F"
#
#
#
# def topStudent(grades):
#     best = None
#     for name in grades:
#         if best == None or average(grades[name]) > average(grades[best]):
#             best = name
#     return best
#
#
#
# grades = {"Ayşe": [85, 92, 78], "Mehmet": [55, 61, 48],
#           "Zeynep": [90, 88, 95], "Can": [70, 65, 80]}
#
#
#
# reportCard(grades)


# # Exercise 5    # Will finish at home
#
# def wordCount(text):
#     txtlist = text.split()
#     for i in txtlist:
#
