#name = input("Введіть ваше ім'я: ")
#age = input("Введіть ваш вік: ")
#print("Привіт", name, ", тобі", age, "!")

# age = int(input("Введіть ваш вік: "))
# if age > 18:
#     print("Вхід дозволено!")
# else:
#     print("Вхід заборонено!")

# import random
# number = random.randint(1, 10)
# for i in range(3):
#     guess = int(input("Guess number from 1 to 10: "))
#     if guess == number:
#         print("Great!")
#         break
#     elif guess > number:
#         print("Lower")
#     else:
#         print("Higher")
# else:
#     print("Your attempts ended. Number = :", number)
#

# start = int(input("Введіть число з: "))
# end = int(input("Введіть число по: "))
# for i in range(start, end + 1):
#     print(i)

# n = int(input("Введіть число n: "))
# for i in range(n, 0, -1):
#     if i % 2 == 0:
#         print(i, end = " ")

# n = int(input("Введіть число: "))
# f = 1
# for i in range(1, n+1):
#     f = f * i
# print(f)

# score = int(input("Введіть кількість балів: "))
# if score <= 49:
#     print("Незадовільно")
# elif score <= 69:
#     print("Задовільно")
# elif score <= 89:
#     print("Добре")
# else:
#     print("Чудово")

# a = int(input("Enter first numbers"))
# b = int(input("Enter second numbers"))
# action = input("Enter your action")
# if action == "+":
#     print("Result:",a + b)
# elif action == "-":
#     print("Result:",a - b)
# if action == "*":
#     print("Result:",a * b)
# elif action == "/":
#     if b == 0:
#         print("division on zero")
#     else:
#         print("Result:", a / b)