'''Enter row : 3
Enter col : 4
5 5 5 5 
6 6 6 6 
7 7 7 7 
'''

# rows = int(input("Enter row : "))
# cols = int(input("Enter col : "))
# value = cols
# for row in range(rows):
#     value += 1
#     if value > 9:value = 1
#     for col in range(cols):
#         print(value,end=" ")
#     print()
    
 
'''
Enter row : 3
Enter col : 4
1 2 3 4 
5 6 7 8 
9 1 2 3   '''  


# rows = int(input("Enter row : "))
# cols = int(input("Enter col : "))
# value = 1
# for row in range(rows):
#     for col in range(cols):
#         print(value,end=" ")
#         value += 1
#         if value > 9:value = 1
#     print()

'''
Enter row : 4
Enter col : 4
5 5 5 5 
6 6 6 6 
7 7 7 7 
8 8 8 8 

r = int(input("Enter a row: "))
c = int(input("Enter a col: "))
value = r
for i in range(r):
    value +=1
    for j in range(c):
        print(value,end=" ")
    print()
'''
'''
Enter a num : 6

6 6 6 6 6 6 
6 6 6 6 6 
6 6 6 6 
6 6 6 
6 6 
6 

num = int(input("Enter a num : "))
for i in range(num):
    for j in range(num):
        if i<=j:
            print(num,end=" ")
            # num +=1
    print()
'''

# output-

'''Enter num :4
1 
2 3 
4 5 6 
7 8 9 10 '''

# num = int(input("Enter num :"))
# value = 1
# for i in range (num):
#     for j in range(num):
#         if (i+j)==num-1:
#             print(value,end=" ")
#             value += 1
#         else:
#             print(" ",end=" ")
#     print()
            

# num = int(input("Enter num :"))
# value = num
# for i in range (num):
#     for j in range(num):
#         if i<=j:
#             print(chr(value),end=" ")
#             value -= 1
#         else:
#             print(' ',end=" ")
#     print()

'''
      4
    4 3
  4 3 2 
4 3 2 1 '''

# n = int(input("enter num: "))
# value = ord('A')
# for i in range(n):
#     for j in range(n):
#         if (i+j)<= n+1:
            
#         # if (i+j)<= n+1:
        
#             print(chr(value),end=" ")
#             value += 1
#     else:
#             print(" ",end=" ")
#     print()
    
    # (i+j) 
    

num = int(input("Enter num :"))
value = 1
for i in range (num):
    for j in range(num):
        if i==j:
            print(value,end=" ")
            value += 1
        else:
            print(" ",end=" ")
    print()