# Dunder __builtins__, __init__
a = 200
print("a:", a)
message = "hello world!"
print(message)

print("Hello World!")
print("PYTHON: Everything is OBJECT!")  # pythonda hamm narsa object
print(message)

result = type(message)
print("result:", result)

""" In Python, there are builtin tools:
(1) TYPES > int, float, str, list, dict
(2) FUNCTION > print(), len(), input(), type()
(3) TYPES > True, False, None
"""
# print(dir(__builtins__))


#  truthy: True, number(5), "hello", .....  => true
#  falsy:Python'da: Bo'sh bo'lgan barcha to'plamlar ([], {}, (), set()) Falsy (False) hisoblanadi!  False, null, 0, '', undefined   => false

test_falsy = "" or False or None or 0
print("The FALSY:", bool(test_falsy))

test_truthy = 45
print("The FALSY:", bool(test_truthy))
