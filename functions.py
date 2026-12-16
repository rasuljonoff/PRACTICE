"""FUNCTIONS
(1) DEFINE vs CALL
(2) PARAMETR vs ARGUMENT
(3) KEYWORD & DEFAULT ARGUMENTS
(4) SCOPE
"""

print("&&&& DEFINE vs CALL &&&&")
# built in function > print() type()
# function - reusable block of code!
# instead of block {} in JAVA, Python uses indentation!


# DEFINE - build - parametr
# def greet(a):
#     print(f"How do you do, {a}")


# def greeting(b):
#     print(f"greeting is executed")
#     return f"Hi {b}"


# # CALL - execute - argument
# result1 = greet("MIKE")
# # greet("MIKE")
# print(
#     "result1:", result1
# )  # javobi none bu js dagi undefinet hisoblanadi. hamda void hisoblanadi.

# result2 = greeting("BEN")
# print("result2:", result2)


# print("&&&& KEYWORD & DEFAULT ARGUMENTS &&&&")


# # DEFINE
# def give_greet(name, age=21):
#     print("give_greet is executed")
#     return f"Hi {name}, you are {age} years old!"


# # CALL
# result3 = give_greet(name="justin", age=23)
# print("result3:", result3)

# result4 = give_greet("MIKE")
# print("result4:", result4)


print("&&&& SCOPE &&&&")
b = 100  # 3


# DEFINE
def calculate(a, b):  # 2
    c = a * b  # 1
    print(f"the c value: {c}")


# CALL
calculate(5, 50)
