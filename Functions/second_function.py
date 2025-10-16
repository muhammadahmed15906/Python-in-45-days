def sum_func(a,b):
    sum = a + b
    print(sum)
    
sum_func(5,10)    

def addin_two_numbers(num1,num2):
    print("Number 1 is :" , num1)
    print("Number 2 is :" , num2)
    addition = num1 + num2
    print("Addition of two numbers : " , addition)
    
addin_two_numbers(20,30)

def avg_three_num(n1,n2,n3):
    sum = n1 + n2 + n3
    avg = sum / 3
    return avg

res = avg_three_num(11,25,6)
print(res)

def greet(name):
    print("Welcome to our organization", name)
    
    
greet("Subhan")


def greeting():
    print("Welcome to our organization")
    
    
greeting()

#default arguements
def fullname(fname , mname = "sultan", lname ="khan"):
    print("Hello,",fname, mname, lname)
    
fullname("Subhan") 

#variable arguements
def name(fname , lname):
    print("Hello!",fname,lname)
    
name("Ali","Khan")

#Function with *args (Tuples of Arguements)
def naming(*name):
    print("Hello",name[0],name[1],name[2])
    
naming("Ali","Khan","Jutt")

#Function with return type
def names(fname , lname):
    return "Hello! and welcome",fname,lname

print(names("tariq","masood"))
    