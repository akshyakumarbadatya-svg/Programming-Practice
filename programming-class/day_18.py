# ! Recursion:
# function calling again again

# def function(n):
#     if n < 4:
#         print(n,end=" ")
#         function(n+1)
#     print(n,end=" ")
    
# function(0)
# print("Start")

# ! displaying 1 to n number

# def display(n):
#     if n!=1:
#         display(n-1)
#         print(n,end=" ")
# n = int(input("Enter the number : "))
# display(n)

# ! displaying 1 - n number

# def display(n):
#     print(n,end=" ")
#     if n!=1:
#         display(n-1)
# n = int(input("Enter the number : "))
# display(n)

# ! factorial of number

# def fact(n):
#     if n == 0:
#         return 1
#     return n*fact(n-1)
# n = int(input("Enter a num : "))
# print(fact(n))

#! sum of n number
# def summation(n):
#     if n == 0:
#         return 0
#     return n+summation(n-1)
# n = int(input("Enter a num : "))
# print(summation(n))

# n = 10202
# #! o/p - 5
# def count(n):
#     if n< 10:
#         return 1
#     return 1+count(n//10)
# print(count(n))
# ! sum of digit

# n = 10203
# def sum_of_digit(n):
#     if n == 0:
#         return 0 
#     return n%10+sum_of_digit(n//10)
# print(sum_of_digit(n))

# ! product of a number
# n = 8
# def proudct_of_digit(n):
#     if n == 0:
#         return 1
#     return n%10*proudct_of_digit(n//10)
# print(proudct_of_digit(n))

# ! gcd
# def Gcd(a,b):
#     if b==0:
#         return a 
#     return Gcd(b,a%b)
# print(Gcd(12,8))

# n = int(input("Enter the num : "))
# def fun(n):
#     if n>0:
#         print(n,end=' ')
#         fun(n+1)
# fun(n)

# !getrecursion limit
import sys
print(sys.getrecursionlimit())
'''
fibonanci series
decimal o binary
sum of odd num
sum of even num
'''

