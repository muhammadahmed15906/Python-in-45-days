x = "Global"

def outer_func():
    x = "nonlocal"
    def inner_func():
        x = "local"
        print("Inside Inner Function: ", x) 
    inner_func()
    print("Inside Outer Function: ", x)

outer_func()
print("Outside All Function: ", x)
