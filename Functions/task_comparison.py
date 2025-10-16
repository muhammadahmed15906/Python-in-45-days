x = 1000
y = 1000
print(x is y)# False because different memory location

a = 255
b = 255
print( a is b)#true because python caches small integers from -5 to 256

c = 10
d = 10
print(c is d)#true because python caches small integers 