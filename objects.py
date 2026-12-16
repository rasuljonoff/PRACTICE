"""OBJECTS
(1) What is OBJECT
(2) ITERABLE OBJECTS & RANGE
(3) DICTIONARY
(4) Error Handling System
"""

import array  # package/module
import math
from math import ceil, asin

print("&&&& What is OBJECT &&&&")
# an OBJECT has state and method properties.
# Everything is OBJECT in Python.

print(type("Hello World!"))
print(type(100))
print(type(True))
print(type(array))
print(type(math))

# PARADIGM > FUNCTIONAL PROGRAMMING & OOP
# OOP 4 CONCEPTS > ABSTUCTION | ENCAPSULATION | INHERITANSE | POLYMORPHISM
result1 = math.ceil(97.7)  # CALL
print("reault1:", result1)

result2 = ceil(98.7)
print("result2:", result2)


print("&&&& Error Handling System &&&&")
car_dict = dict(name="Toyota", year=2027, electric=True)

try:
    print("Passed Here")
    a = car_dict.speed
    result = car_dict["origin"]
    print("result:", result)
except Exception as err:
    print("General Error:", err)  # bu hamma errorlarni handle qilish uchun.
# except (KeyError, AttributeError) as err:
# print("Error:", err) #bu har iikisida hatolik bolsa handle qilish imkoni
# print("No Origin State Property Found:", err)
# except AttributeError as err:
# print("No Speed Found:", err)# bu har bittasini alohida handle qilish imkoni
else:
    print("Executed Succesfully Whithout Errors")
finally:
    print("Finnaly Closing Logic")
