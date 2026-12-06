# ! Assignment-1
'''Q1. Enter a num :  3
            1 
            2 2 
            3 3 3
'''

# num = int(input("Enter a num :  "))
# value = 1
# for row in range (1,num+1):
#   for column in range(1,row+1):
#     print(value,end=" ")
#   print()
#   value +=1
#   if value > 9:value = 1

'''Q2. Enter a num : 4
            1 
            1 2 
            1 2 3 
            1 2 3 4 
''' 
# num = int(input("Enter a num : "))
# for row in range(1,num+1):
#   value = 1
#   for col in range(1,row+1):
#     print(value,end=" ")
#     value += 1
#   print()

#! Q3.Enter num : 4
      # 1
      # 2 3 
      # 4 5 6 
      # 7 8 9 1 
      
# n = 4
# v = 1
# for row in range(1,n+1):
#   for j in range(1,row+1):
#     print(v,end=" ")
#     v +=1
#     if v > 9: v=1
#   print()

#! Q4.
      # A 
      # B B 
      # C C C 
      # D D D D 

# n=4
# value = ord('A')
# for i in range(1,n+1):
#   for j in range(1,i+1):
#     print(chr(value),end=" ")
#   print()
#   value += 1
#   if value > ord('Z'):value =65

#!Q5.Enter a num :4
#             A 
#             A B 
#             A B C 
#             A B C D 


# n = int(input("Enter a num :"))
# for row in range(1,n+1):
#   value = ord('A')
#   for col in range (1,row+1):
#     print(chr(value),end=" ")
#     value += 1
#     if value> ord('Z'):value = 65
#   print()

#! Q6.Enter a num : 4
    # A 
    # B C 
    # D E F 
    # G H I J 

# n = int(input("Enter a num : "))
# value = ord('A')
# for row in range(1,n+1):
#   for col in range(1,row+1):
#     print(chr(value),end=" ")
#     value +=1
#   print()
#   if value > ord('Z'):value = 65
  
  #! Q7.Enter a num : 4
        # 4 
        # 3 3 
        # 2 2 2 
        # 1 1 1 1 
  # num = int(input("Enter a num : "))
  # value = num
  # for row in range (1,num+1):
  #   for col in range(1,row+1):
  #     print(value,end=" ")
  #   print()
  #   value -= 1

#! Q8.Enter a num : 4
    # 4 
    # 4 3 
    # 4 3 2 
    # 4 3 2 1 
    
    
# num = int(input("Enter a num : "))
# for row in range(1,num+1):
#   value = num
#   for col in range(1,row+1):
#     print(value,end=" ")
#     value -= 1
#     if value < 0 : value = 1
#   print()

#! Q9.Enter a num :4
      # Z 
      # Y Y 
      # X X X 
      # W W W W 

n = int(input("Enter a num :"))
value = ord('Z')
for row in range(1,n+1):
  for col in range (1,row+1):
    print(chr(value),end=" ")
  print()
  value -= 1
  if value == ord('A'):value = 98
  
