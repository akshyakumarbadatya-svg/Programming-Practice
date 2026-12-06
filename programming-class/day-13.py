# ! find smallest num of given digits 
# num = 18342
# min_value =num%10
# while num>0:
#     if num%10<min_value:
#         min_value = num %10
#     num //= 10
# print("Smallest digit : ",min_value)
num = 18342
# ! find highest num of given digits 
# max_value =num%10
# while num>0:
#     if num%10 > max_value:
#         max_value = num %10
#     num //= 10
# print("highest digit : ",max_value)


# ! armstrong number

# num =int(input("Enter a num : "))
# length = len(str(num))
# armstr_n =0
# temp = num
# while temp > 0:
#    armstr_n += (temp%10)**length
#    temp//=10
# if armstr_n == num:
#         print(f"{num} is Armstrong Number")
# else:
#         print(f"{num} is not an Armstrong Number")

#! n number of armstrong number   
# num =int(input("Enter a num : "))
# for i in range(1,num):
#     length = len(str(num))
#     armstr_n =0
#     temp = i
#     while temp > 0:
#         armstr_n += (temp%10)**length
#         temp//=10
#     if armstr_n == i:
#         print(i) --not working..
#! n number of armstrong number   
# num =int(input("Enter a num : "))
# count = 0
# i = 1
# while count!=num:
#     length = len(str(num))
#     armstr_n =0
#     temp = i
#     while temp > 0:
#         armstr_n += (temp%10)**length
#         temp//=10
#     if armstr_n == i:
#             print(i,end=" ")
#             count += 1
#     i+=1
# print()

#! find strong number 
num = 145
rem = num % 10
res = 0
fac = 1
for i in range (1,rem+1):
    fac *=i
    res = fac
print(fac)
#! reverse the list 

