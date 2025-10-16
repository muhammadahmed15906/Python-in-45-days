x = "Global"

def outer_function():
    x = "enclosing"
    def inner_function():
        x = "local"
        print("Inside Inner Function: ", x)
    inner_function()
    print("Inside Outer Function: ", x)
        
outer_function()
print("Outside All Function: ", x)


