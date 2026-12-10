'''
Assignment :
this is a function
my name is .....
i am from .....
i have completed .....
thank you for your time 😊
'''


#! 1st way - without @

def introduction(students):
    def wrapper(name,location,degree):
        print("This is students introduction Session")
        students(name,location,degree)
        print("Thanks For Your Time 😊")
    return wrapper
def my_introduction(name,location,degree):
    print(f"this is {name}".capitalize())
    print(f"i am from {location}".capitalize())
    print(f"i have completed my {degree}".capitalize())
    
res = introduction(my_introduction)
res("Pakshi","Karnataka","Masters")


# ! 2nd way - with @

# def introduction(students):
#     def wrapper(name,location,degree):
#         print("this is Student Introduction Session")
#         students(name,location,degree)
#         print("Thanks For Your Time😊")
#     return wrapper
# @introduction
# def my_introduction(name,location,degree):
#     print(f"this is {name}")
#     print(f"i am from {location}")
#     print(f"i have completed {degree}")
# my_introduction("akshya","Odisha","MCA")