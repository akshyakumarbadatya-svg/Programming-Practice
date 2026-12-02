"""1.
Enter the row :4
Enter the column :4
1 * 2 * 
3 * 4 * 
5 * 6 * 
7 * 8 * 

row = int(input("Enter the row :"))
column = int(input("Enter the column :"))
value = 1
p = True
for i in range(row):
    for j in range(column):
        if p:
            print(value,end=" ")
            value += 1
            if value>9:value>1
            p = False
        else:
            print("*",end=" ")
            p = True
            
    print()"""

"""2.
Enter the num : 3
*     
* *   
* * * 

num = int(input("Enter the num : "))

for i in range(num):
    for j in range(num):
        if i>=j:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
"""

"""
3.Enter the num : 5
* * * * * 
  * * * * 
    * * * 
      * * 
        * 

num = int(input("Enter the num : "))

for i in range(num):
    for j in range(num):
        if i<=j:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()"""
    

"""
Enter the num : 4
*       
  *     
    *   
      *    
num = int(input("Enter the num : "))

for i in range(num):
    for j in range(num):
        if i==j:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
"""
"""
Enter the num : 5
        * 
      *   
    *     
  *       
*       

num = int(input("Enter the num : "))

for i in range(num):
    for j in range(num):
        if (i+j)==num-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
"""
"""

Enter the num : 5
* * * * * 
  * * * * 
    * * * 
      * * 
        * 
num = int(input("Enter the num : "))

for i in range(num):
    for j in range(num):
        if i<=j:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
"""
"""
Enter the num : 5
* * * * * 
  * * * * 
    * * * 
      * * 
        * 

num = int(input("Enter the num : "))

for i in range(num):
    for j in range(num):
        if i<=j:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()"""