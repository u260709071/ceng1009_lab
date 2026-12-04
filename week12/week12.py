#Exercise 1

# def combineLists(ls1, ls2):
#     combinedList = ls1 + ls2
#     print(combinedList)
#
# list1 = [1, 2, 3, 4]
# list2 = ['Red', 'Green', 'Black']
#
# combineLists(list1, list2)


#Exercise 2

# def checkListB(ls1, ls2):
#     for i in ls1:
#         if i in ls2:
#             print(i)
#
# list_a = [1,2,3,4,5]
# list_b = [3,4,5,6,7]
#
# checkListB(list_a, list_b)
#

#Exercise 3

# def checkPalindrome(ls):
#     reversed_ls = []
#     for i in ls:
#         reversed_ls.insert(0, i)
#     if ls == reversed_ls:
#         print("Palindrome")
#     else:
#         print("Not Palindrome")
#
# list = [1,2,3,2,1]
#
# checkPalindrome(list)


#Exercise 4

# def second_largest(arr):
#     largest = max(arr)
#     second = None
#     for i in arr:
#         if i != largest:
#             if second is None or i > second:
#                 second = i
#     return second
#
# list = [1,2,3,4,5,6,7,8,9]
#
# print(second_largest(list))


#Exercise 5

# def filter_range(lst):
#     new_lst = []
#     for i in lst:
#         if 10 <= i <= 50:
#             new_lst.append(i)
#     return new_lst
#
# list = [5,10,25,50,51,33,8,453975]
#
# print(filter_range(list))


#Exam Answers

#Question 1

# def interleaveStrings(s1, s2):
#     result = ""
#     for i in range(len(s1)):
#         result += s1[i] + s2[i]
#     return result
#
# print(interleaveStrings("CAT", "DOG"))


#Question 2

# def factorial(n):
#     result = 1
#     for i in range(1,n+1):
#         result = result * i
#     return result
#

# def  isStrong(n):
#     total = 0
#     for digit in str(n):
#         total = total + factorial(int(digit))
#     return total == n
#
# print(isStrong(145))


#Question 3

# passed = 0
# failed = 0
# total = 0
# count = 0
#
# score = int(input("Enter score: "))
#
# while score != -1:
#     if score >= 60:
#         passed = passed + 1
#     else:
#         failed = failed + 1
#     total = total + score
#     count = count + 1
#     score = int(input("Enter score: "))
#
# print("Passed: ", passed)
# print("Failed: ", failed)
# if count == 0:
#     print("No scores entered")
# else:
#     print("Average", total/count)


#Question 4

def modify(x, numbers):
    x += 5
    numbers[0] = x
    numbers.append(x*2)
    return x

a = 3
list1 = [1,2,3]
list2 = list1
list3 = list1[:]

b = modify(a, list1)
list2[1] = a + b
list3.append(b)

print(a, b)
print(list1)
print(list2)
print(list3)