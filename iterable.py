print("&&&& ITERABLE OBJECTS & RANGE &&&&")
# Iterate Objets > string, dictionary, tuple, list, range, map, filter

range_obj = range(3)  # 0, 1, 2
print("range_obj:", range_obj)

for letter in "MIT":
    print(f"The letter: {letter}")
for ele in range_obj:
    print(f"The element: {ele}")

    print("&&&& DICTIONARY &&&&")
    # Dictionary is JSON Object!
    person = {"name": "MIKE", "age": 21, "single": True}
    person_obj = dict(name="MIKE", age=21, single=True)
    print(f"The Person:, {person}")
    print(f"The Person_obj: {person_obj}")

# method: get()
# name = person_obj ["name"]
name = person_obj.get("name")
hobby = person_obj.get("hobby")
balance = person_obj.get("balance", 0)
print(f"The Name: {name}, hobby: {hobby} and balance: {balance}")


del person_obj["single"]
for key in person_obj:
    print(f"The Key: {key} => value {person_obj.get (key)}")
