# == operator compares values of both the operands and checks for value equality.
# is operator compares the memory locations of both the operands and checks for identity.
a  = [1,2,3,4,5]
b = a
c = [1,2,3,4,5]

print(a == b) # True because values are same
print(a == c) # True because values are same
print(a is b) # True because both point to same memory location
print(a is c) # False because different memory location