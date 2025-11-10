# A Simple Function
def greet():
    print("Hello World")
greet()

# Function with Parameters
def greet_user(name):
    print("Hello", name, "nice to meet you")
greet_user("Tracy")

# Function that Returns a Value
def add_numbers(a,b):
    results = a+b
    return results

# Default Argument
def greet(name = "Guest"):
    print("Hello", name)
greet()
greet("Alice")


#Variable-length Arguments
def add_all(*numbers):
    total = 0
    for n in numbers:
        total += n
    return total
print(add_all(1,2,3,4,5))

# Return Statement
def square(num):
    return num * num
results = square(4)
print(results)


# None Return Type
def say_hello():
    print("Hello!")
    print(say_hello())  # This will print None since the function does not return anything


# Scope of Variables: local and global variables
x = 10  # Global variable

def show():
    y = 5  # Local variable
    print("Inside function:", x,y)

show()
print("Outside function:", x)

#lambda Functions
square = lambda x: x * x


   
