#length of a string
word = "Python"
print(len(word))

# type of a variable 
number = 10
print(type(number))

#input from user
name = input("Enter Your Name:")
print("Hello" + name )

# converting string to integer
num1 = input("Enter a number:")
num2 = input("Enter another number:")
sum = int(num1) + int(num2)
print("The sum is:" + str(sum))

#max price finding through max function
price =[100,120,360,20,76]
highest_price = max(price)
print("The highest price in the menu is ",  highest_price )

#sorted function
ratings = [4.5,6.3,3.9,5.7]
sorted_ratings = sorted(ratings)
print("The worst rating f this restaurant is : ", sorted_ratings)

#range function is used to generate a sequence of numbers
for i in range(5):
    print("The sequence of a number is ", i + 1 ,"the number")
    
    
#evaluate function
expression = "2 + 3 * 4 - 5"
result = eval(expression)
print("The result of the expression is:", result)

#id function is a function that returns the memory address of an object
x = 54
print("The memory address of x is : ", id(x))