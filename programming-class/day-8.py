"""Enter n :4
      *   
    *   *   
  *   *   *   
*   *   *   *   

n = int(input("Enter n :"))
for i in range(n):
    for j in range(n-1-i):
        print(" ",end=" ")
    for k in range(i+1):
        print("*",end="   ")
        
    print()"""
    
"""
Enter n :4
      1   
    2   3   
  4   5   6   
7   8   9   10   
n = int(input("Enter n :"))
value = 1
for i in range(n):
    for j in range(n-1-i):
        print(" ",end=" ")
    for k in range(i+1):
        print(value,end="   ")
        value +=1
    print()
    """

"""Enter n :4
      1   
    2   2   
  3   3   3   
4   4   4   4   
n = int(input("Enter n :"))
value = 0
for i in range(n):
    value +=1
    for j in range(n-1-i):
        print(" ",end=" ")
    for k in range(i+1):
        print(value,end="   ")
    print()"""
    
"""Enter n :5
        1   
      1   1   
    1   2   1   
  1   3   3   1   
1   4   6   4   1   
    
import math
n = int(input("Enter n :"))
value = 0
for i in range(n):
    for j in range(n-1-i):
        print(" ",end=" ")
    for k in range(i+1):
        print(math.comb(i,k),end="   ")
    print()"""
    
"""Entere num :9
* * * * * * * * * 
*               * 
*               * 
*               * 
*               * 
*               * 
*               * 
*               * 
* * * * * * * * * 


num = int(input("Entere num :"))
for i in range(num):
    for j in range(num):
        if i==0 or i==num-1 or j==0 or j==num-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print() """
"""
* * * * * * * * * 
*               * 
*               * 
*               * 
*       *       * 
*               * 
*               * 
*               * 
* * * * * * * * * 

num = int(input("Entere num :"))
for i in range(num):
    for j in range(num):
        if i==0 or i==num-1 or j==0 or j==num-1 or i+j==num-1 or (i==num//2 and j==num//2):
            print("*",end=" ")
        else:
            print(" ",end=" ") pending..
    print() """
    
"""
Entere num :5
        *         
      *   *       
    *       *     
  *           *   
* * * * * * * * * 
num = int(input("Entere num :"))
for i in range(num):
    for j in range(2*num-1):
        if j-i==num-1 or i+j==num-1 or i==num-1 :
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
     """
"""
Entere num :5
* * * * * * * * * 
  *           *   
    *       *     
      *   *       
        *         
num = int(input("Entere num :"))
for i in range(num):
    for j in range(2*num-1):
        if i==j or i==0 or i+j==2*num-2:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()"""
"""
*         
* *       
*   *     
*     *   
*       * 
*     *   
*   *     
* *       
*         
num = 5  
for i in range(2*num-1):
    for j in range(num):
        if i==j or j==0 or i+j==2*num-2:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
"""