""" sum of n numbers
n = int(input("Enter n : "))
print(n*(n+1)//2)
"""


# n = int(input("Enter n : "))
# fac = 1
# for i in range(1,n+1):
#     fac = fac * i
#     # fac = 1*1=1
#     # fac = 1*2=2
#     # fac = 2*3=6
#     # fac = 6*4=24
#     # fac = 24*5=120
# print(fac)

"""
Assignment:
1.prouduct of 1-n even num
2.product of n even num 
3.prouduct of 1-n odd num
4.product of n odd num 


"""

# n = int(input("Enter a num :"))
# for i in range (1,n//2+1):
#     # 5//2 = 2+1
#     if n%i ==0:
#         print(i,end=" ")
# print(n)


# count of factor of n along with prime number or not same logic
n = int(input("Enter a num :"))
factor = 0
for i in range (2,n//2+1):
    if n%i ==0:
        factor += 1
        # break
if factor ==2:
    print('prime number')
else:
    print("not prime num")
# print(factor)


# n = int(input("Enter a number: "))

# factor_count = 0

# for i in range(1, n + 1):
#     if n % i == 0:
#         factor_count += 1

# print("Total factors:", factor_count)

# if factor_count == 2:
#     print("Prime Number")
# else:
#     print("Not Prime Number")

# 1.prouduct of 1-n even num
n = int(input("Enter n : "))
product = 1
for i in range(2, n + 1, 2):
    product *= i
print(product)  
