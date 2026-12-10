# ! Normal Function
# def greet(name):
#     print(f"this is {name}")
    
# greet("Poornima")

# ! Miscellenous function

def location(city):
    print(f"from {city}")
    
my_city = location
# print(my_city)
my_city("Berhampur")

# ! nested function
def outer():
    def inner():
        print("i am inner function")
    inner()
outer()
# !function calling another function
def fun1():
    print("Start of function 1")
    print("this is function 1")
    fun2()
    print("End of function 1")
def fun2():
    print("start of function 2")
    print("this is function 2")
    fun3()
    print("End of fun2")
def fun3():
    print("start of function 3")
    print("this is function 3")
    print("End of fun3")
    
fun1()
# ! function returning another fucntion adress

def is_even_odd(n):
    def is_even():
        print(f"{n} is Even Number")
    def is_odd():
        print(f"{n} is odd Number")
    
    if n%2 ==0:
        return is_even
        # return "even number"
    else:
        return is_odd
        # return "odd number"
    
res = is_even_odd(int(input("Enter a num : ")))
res()

# ! function passed as an arugument to another function

def sayHello(name):
    print(f"Hello {name}")
    
def greet(var):
    user_name = input("Enter the naem : ")
    var(user_name)
greet(sayHello)

#! crieteria of this function we should not do direct 
# calling the funtion
# storing in a variable
# call the function directly inside of another function
