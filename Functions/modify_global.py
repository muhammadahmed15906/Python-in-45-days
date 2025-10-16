counter = 0 # Global variable

def increment():
    global counter # Use the global keyword to modify the global variable
    counter += 1
    print("Updated Counter Value: ", counter)
    
increment()