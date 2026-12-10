# Assignment -- 
#! 1.n number of strong num 
#! 2.palindrome num
#! 3.1 to n perfect num 
#! 4.n perfect num



#! perfect number ; sum of all divsor ==num

# num = int(input("Enter a num : "))
# sum = 0
# for i in range(1,num//2+1):
#     if num%i ==0:
#         sum += i
# if sum ==num:
#     print("Perfect num")
# else :
#     print("Not a perfect num")
    
    
#!Spy num -
# sum of digits are == product

num = int(input("Ente n: "))#23,2
sum = 0 #3,2 =5
product = 1#3,6
while num > 0:
    sum += num%10
    product *= num%10
    num//=10
if sum == product:
    print("Perfecet Number")
else:    
    print("not Perfecet Number")


#! Harshads num ,divisble by its even num digit

# num = int(input("Enter the num : "))
# temp = num
# sum = 0
# while temp>0:
#     sum += temp%10
#     temp//=10
# if num%sum ==0:
#     print(num,"Harshads Number")
# else:
#     print(num,"Not Harshads Number")
#! Neon number -sum of digits of square with matching the num
# num = int(input("Enter the num : "))
# temp = num**2
# sum = 0
# while temp>0:
#     sum += temp%10
#     temp//=10
# if sum ==num:
#     print(num,"is a Neon Number")
# else:
#     print(num,"Not a Neon Number")

# 1 to no disarium num
# n disarium num
# 1 3 5

#! disarium number
# ? n disarium num
# num = int(input("Enter the num : "))
# temp = num
# power = len(str(num))
# sum = 0
# while temp > 0:
#     sum += (temp%10)**power
#     temp//=10
#     power -=1
# if sum ==num:
#     print("disarium num")
# else:
#     print("Not disarium num")

#! automorphic num
# n=25
# if str(n**2).endswith(str(n)):
#     print("Automorphic Num ")
# else:
#     print("Not an Automorphic Num ")
#! Happy Number :repeated sum of squared digits eventually becomes 1

# n = 19
# 1**2 + 9**2 = 82
# 8**2 + 2**2 = 68
# 6**2 + 8**2 = 100

# sum = 0
# while len(str(n))>1:
#     sum = 0
#     while n>0:
#         sum += (n%10)**2
#         n//=10
#     n = sum
# if n==1:
#     print("happy number")
# else:
#     print("not a happy number")
    
    
    






    
    
    
    

    


    
    