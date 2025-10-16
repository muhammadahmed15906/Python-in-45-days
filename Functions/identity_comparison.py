a = [1,2,3,4] # identity comparison
b = a #Both point to same memory location
c = [1,2,3,4] #Different object with same value
print(a is b)# True because same memory location
print(a is c) # False because different memory location