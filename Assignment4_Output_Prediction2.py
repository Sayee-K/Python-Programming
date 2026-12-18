S = "Python"
print(id(S)) # It will give us the id (memory location)

S = S + "3"
print(id(S)) # It will give us the new id (memory location) because string is immutable and cannot be modified after creation. So, it will create a new object in memory and assign it to S.