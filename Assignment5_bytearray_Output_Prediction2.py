ba = bytearray([65,66,67])  # Create a bytearray object with the values 65, 66, 67
ba[0] = 97                  # Modify the first element of the bytearray to 97
print(ba)                   # It will print the bytearray object bytearray(b'aBC')
# output will be bytearray(b'aBC') because the first element was changed from 65 (which corresponds to 'A') to 97 (which corresponds to 'a').
# the bytearray object is mutable, which means its elements can be changed after it is created, unlike bytes objects which are immutable.
# thats why the output is bytearray(b'aBC') instead of bytearray(b'ABC').