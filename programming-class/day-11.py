from functools import reduce
#!1.to print all prime num-

num = int(input("Enter N :"))
for i in range (2,num+1):
    fac_count = 0
    for j in range(2,i//2+1):
        if i % j ==0:
            fac_count += 1
            break
    if fac_count ==0:
        print(i,end=" ")
print()

# num = int(input("Enter N :"))
# for i in range (2,num+1):
#     fac_count = 0
#     for j in range(2,i//2+1):
#         if i % j ==0:
#             fac_count += 1
#             break
#     if fac_count ==0:
#         print(i,end=" ")    

"""def sum(n:int):
    return ([x for x in range(1,n+1)])
print(sum(5))"""

#! Find factrial of a given number
# n = int(input("Enter  n :"))
# fact = reduce(lambda a,b:a*b ,[x for x in range (1,n+1)])
# print(fact)


#!
# n = int(input("Enter n"))
# count = 0
# while count!=n:
#     count = 0
#     for j in range (2,n//2+1):
#         if n%j ==0:
#             count += 1
#             break
#         print(count==0) 
#         exit()
 

#! Prime Number (true) or false
# def is_prime(n:int):
#     count =0
#     for i in range(2,n//2+1):
#         if n%i ==0:
#             count +=1
#             break
#     return count==0
# print(is_prime(5))


    