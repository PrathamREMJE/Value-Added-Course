a = "Hello"
addr1 = id(a)
print(a)
print(addr1)
a += "World"
addr2 = id(a)
print(addr2)
print(a)
c= "Hello"
addr3 = id(c)
print(c)
print(addr3)

import ctypes

print(f"Value store in {addr1} is {ctypes.cast(addr1,ctypes.py_object).value}")