# decorator example ,without @(internal)
# decorator function,decorated function

# decorator function/decoration items 
# / outer function

"""def my_decorators(para):
    def wrapper():
        # extra behaviour
        print("Stat of Function")
        para()#3rd step
        print("end of function")
    return wrapper#4th step
# decorated function / original function

def my_function():
    print("I am a function")
res = my_decorators(my_function)
res()"""

#decorator example with @
# decorating function 
def my_decorator(pare):
    def wrapper():
        print("start of function")
        pare()
        print("End of function")
    return wrapper
@my_decorator
def my_fun():
    print("I am a function")
my_fun()