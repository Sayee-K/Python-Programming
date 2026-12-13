a = 10
b = 10

# gives same id ( memory address) its immutable data type
print(id(a)) 
print(id(b))

# gives different id ( memory address) its mutable data type
a = [10]
b = [10]

print(id(a))
print(id(b))