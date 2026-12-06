#! Enter a num : 4
# * * * * 
#   * * * 
#     * * 
#       * 

# num = int(input("Enter a num : "))
# for row in range(1,num+1):
#     for col in range(1,num+1):
#         if row<=col:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")         
#     print()

#!Enter a num : 4
# A B C D 
#   A B C 
#     A B 
#       A 

# num = int(input("Enter a num : "))
# for row in range(1,num+1):
#     value = ord('A')
#     for col in range(1,num+1):
#         if row<=col:
#             print(chr(value),end=" ")
#             value += 1
#         else:
#             print(" ",end=" ")         
#     print()  

#! Enter a num : 4
# A B C D 
#   E F G 
#     H I 
#       J 


# num = int(input("Enter a num : "))
# value = ord('A')
# for row in range(1,num+1):
#     for col in range(1,num+1):
#         if row<=col:
#             print(chr(value),end=" ")
#             value += 1
#         else:
#             print(" ",end=" ")         
#     print()  



#! Enter a num : 4
# 4 3 2 1 
#   4 3 2 
#     4 3 
#       4 

# num = int(input("Enter a num : "))
# for row in range(1,num+1):
#     value = num
#     for col in range(1,num+1):
#         if row<=col:
#             print(value,end=" ")
#             value -= 1
#         else:
#             print(" ",end=" ")         
#     print()  


#! Enter a num : 4
# 4       
#   5     
#     6   
#       7 

 
# num = int(input("Enter a num : "))
# value = num
# for row in range(1,num+1):
#     for col in range(1,num+1):
#         if row==col:
#             print(value,end=" ")
#             value += 1
#         else:
#             print(" ",end=" ")         
#     print()  


#! Enter a num : 4
# 1       
#   *     
#     2   
#       * 

# num = int(input("Enter a num : "))
# value = 1
# for row in range(1,num+1):
#     for col in range(1,num+1):
#         if row==col:
#             if row%2!=0:
#                 print(value,end=" ")
#                 value += 1
#             else:
#                 print("*",end=" ")
#         else:
#             print(" ",end=" ")         
#     print()  



num = int(input("Enter a num : "))
mid = num//2
value = 1
length = len(str(num))
for row in range(num):
    for col in range(num):
        if row ==num-1 or row == 0 or row == mid or col ==mid or col == 0 or col == num-1:
            print(str(value).zfill(len(str(value))),end=" ")
            value +=1
        else:
            print(" ",end=" ")
    print()
 
