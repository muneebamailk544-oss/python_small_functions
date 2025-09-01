import json

# x = '{ "name":"John", "age":30, "city":"New York", "Block": "A"}'

# y = json.loads(x)

# print(y["city"])
#json.loads json ko python me convert krta hai
#Python object → JSON string


# x = {
#     "name" : "Zarrish",
#     "age" : "10",
#     "class" : "6th",
#     "City" : "Faisalabad",
#     "Block" : "B"
# }

# result = json.dumps(x)

# print(type(result))
# dict
# list
# tuple
# string
# int
# float
# True
# False
# None

print(json.dumps({"name" : "Zarrish", "age" : "10", "class" : "6th", "City" : "Faisalabad"}))
print(json.dumps(["Apple", "Banana", "Orange", "Pineapple"]))
print(json.dumps(("Red", "Green", "Blue", "Black")))
print(json.dumps("Hello' This is me Muneeba Rasool"))
print(json.dumps(10,))
print(json.dumps(20.0))
print(json.dumps(True))
print(json.dumps(False))
print(json.dumps(None))
# JSON string → Python object
#Matlab Python dict/list ko JSON string mein convert karta hai.