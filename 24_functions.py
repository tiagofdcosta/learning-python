# def format_name(f_name, l_name):
#     #print(f_name.title())
#     #print(l_name.title())
#     if f_name == "" or l_name == "":
#         return "Invalid inputs"
#     formated_f_name = f_name.title()
#     formated_l_name = l_name.title()
#     #print(f"{formated_f_name} {formated_l_name}")
#     return f"{formated_f_name} {formated_l_name}"
#
# print(format_name(input("Your first name: "), input("Your last name: ")))


                    #Exercicio Day10 (Ano bisexto, True or False

# e.g. The year 2000:
# 2000 ÷ 4 = 500 (Leap)
# 2000 ÷ 100 = 20 (Not Leap)
# 2000 ÷ 400 = 5 (Leap!)
# So the year 2000 is a leap year.
#
# But the year 2100 is not a leap year because:
# 2100 ÷ 4 = 525 (Leap)
# 2100 ÷ 100 = 21 (Not Leap)
# 2100 ÷ 400 = 5.25 (Not Leap)

# def is_leap_year(year):
#     if year % 4 == 0:
#         if year % 100 == 0:
#             if year % 400 == 0:
#                 return True
#             else:
#                 return False
#         else:
#             return False
#     else:
#         return False

# year = (int(input("Insert year\n")))
# while True:
#     if True:
#         print(f"The {year} its Leap")
#         break
#     else:
#         print(f"The {year} its Not Leap")
#         break       

# Add two numbers
        # Write add_numbers(a, b) that returns their sum. Call it with 4 and 7, then print the
        #  result. Expected: 11.

# def add_numbers(a, b):
#     return a + b

# a = ""
# b = ""
# a = int(input("What's the first number? "))
# b = int(input("What's the second number? "))
# print(f"The sum of {a} and {b} is: {add_numbers(a, b)}")


        # Convert Celsius to Fahrenheit
        # Write celsius_to_fahrenheit(celsius) that returns the converted temperature. Formula: 
        # celsius * 9 / 5 + 32. Try 0; expected: 32.

# def celsius_to_fahrenheit(celsius):
#     return celsius * 9 / 5 + 32

# celsius = int(input("What's the temperature in Celsius? "))
# print(f"{celsius}°C is equal to {celsius_to_fahrenheit(celsius)}°F")


        # Check for a winner
        # Write compare_scores(player, computer) that returns "You win" if the player’s score is
        #  higher, "You lose" if it’s lower, and "Draw" if they’re equal. Try a few score pairs 
        # and print the returned messages.

# def compare_scores(player, computer):
#     if player > computer:
#         return "You win"
#     elif player < computer:
#         return "You lose"
#     else:
#         return "Draw"

# import random

# player_score = int(input("What's your score? "))
# computer_score = random.randint(0, 10)  
# print(f"Computer's score is: {computer_score}")
# print(compare_scores(player_score, computer_score))



                        # PRIME NUMBERS
# def is_prime(num):
#     if num < 2:
#         return False
#     for i in range(2, int(num ** 0.5) + 1):
#         if num % i == 0:
#             return False
#     return True

# print(is_prime(10))

# def greet():
#     print("Hello")
#     print("Welcome back")
#     print("How are you?")
# greet()


            #Funcions with inputs (Parameters and Arguments)
# def greet_with_name(name):
#     print(f"Hello {name}")
#     print(f"Welcome back {name}")
# greet_with_name("Tiago")

# EXAMPLE
# def life_in_weeks(age):
#     years_remaining = 90 - age
#     weeks_remaining = years_remaining * 52
#     print(f"You have {weeks_remaining} weeks left ")
#
# life_in_weeks(12)



            #Keyword Arguments
# def greet_with (name, location):
#     print(f"Hello {name}")
#     print(f"Your location is {location}")

# greet_with(name = "Tiago", location = "Amadora")


                # RECTANGLE AREA
        # NOTA: 
        # `return area` interrompe a função e devolve o valor armazenado em `area`. 
        # `return` (sem um valor) interrompe a função, mas devolve `None`. Loop infinito do **while**
        # sem «return» significa que o Python continua para a linha seguinte.

                        # TESTE 1
# def area_rectangulo(base, altura):
#     base = float(input("base: "))
#     altura = float(input("altura: "))
#     area = base * altura
#     print(f"Resultado {base} * {altura} = {area} m2")
#     #return base, altura

# base = 0
# altura = 0
# area_rectangulo(base, altura)

                        # TESTE 2
# def area_rectangulo(base, altura):
#         return base * altura

# base = float(input("base: "))
# altura = float(input("altura: "))
# area = area_rectangulo(base, altura)
# print(f"Resultado {base} * {altura} = {area} m2")


            # WORDS IN THE BOOK

# def words_book():
#     pages = int(input("number of pages: "))
#     words_per_page = int(input("words per page: "))
#     total_word = words_per_page * pages
#     print(total_word)

# words_book()


                
                # MAIOR NUMERO
# def maior_numero(a, b, c):
#         if a > b: 
#                 return a
#         elif b > c:
#                 return b
#         else:
#                 return c

# a = input("insere o primeiro numero: ")
# b = input("insere o segundo numero: ")
# c = input("insere o terceito numero: ")
# maior = maior_numero(a, b, c)
# print(f"o numero maior é {maior}")

                # MEDIA
def media(numeros):
        return sum(numeros) / len(numeros)

numeros = []

print("--- MEDIA ---")
while True:
        try:
                a = int(input("insira um numero: "))
                numeros.append(a)
                while True:
                        repeat = input("adicionar numeros? 's' ou 'n': ")
                        if repeat == "s":
                                b = int(input("insira outro numero: "))    
                                numeros.append(b)
                        elif repeat == "n":
                                resultado = media(numeros)
                                print(f"A media é: {resultado}")
                                break
                break
        except ValueError:
                print("ERRO: Inserir numero")


