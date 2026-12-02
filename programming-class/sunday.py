"""1.
Enter n :7
01 02 03 04 05 06 07 
08 09 10 11 12 13 14 
15 16 17 18 19 20 21 
22 23 24 25 26 27 28 
29 30 31 32 33 34 35 
36 37 38 39 40 41 42 
43 44 45 46 47 48 49 """


# n =int(input("Enter n :"))
# value = 1
# for i in range (n):
#     for j in range(n):
#         print(str(value).zfill(len(str(n**2))),end=" ")
#         value += 1
#     print()
    
"""# 2.

# 1 way
Enter n: 4
      * 
    * * * 
  * * * * * 
* * * * * * * 
n = int(input("Enter n: "))
str = 1
spc = n-1

for i in range(n):
    for j in range(spc):
        print(" ",end=" ")
    for k in range(str):
        print("*",end=" ")
    print()
    spc -= 1
    str +=2
    
    
    
    
# 2nd way
n = int(input("Enter n: "))
# str = n-1-i
# spc = 2*i+1

for i in range(n):
    for j in range(n-1-i):
        print(" ",end=" ")
    for k in range(2*i+1):
        print("*",end=" ")
    print()

# 2 ways
Enter n: 4
* * * * * * * 
  * * * * * 
    * * * 
      * """
 
n = int(input("Enter n: "))
str = 2*n-1j
spc = 0

for i in range(n):
    for j in range(spc):
        print(" ",end=" ")
    for k in range(str):
        print("*",end=" ")
    print()
    spc +=1
    str -= 2

n = int(input("Enter n: "))

for i in range(n):
    for j in range(i):
        print(" ",end=" ")
    for k in range(2*(n-i)-1):
        print("*",end=" ")
    print()


"""Enter num :5
*****
*****
*****
*****
*****

n=int(input("Enter num :"))
for i in range(n):
    print("*"*n)"""

"""Entere n: 3
1 1 1 
2 2 2 
3 3 3 

n= int(input("Entere n: "))
for i in range(1,n+1):
    print((str(i)+" ")*n)
    """
"""Entere n: 4
****
***
**
*
n= int(input("Entere n: "))
for i in range(n,0,-1):
    print("*"*i)"""
    


"""Entere n: 4
   *
  **
 ***
****
n= int(input("Entere n: "))
for i in range(1,n+1):
    print(" "*(n-i)+"*"*i)"""


"""Entere n: 4
****
 ***
  **
   *
n= int(input("Entere n: "))
for i in range(n,0,-1):
    print("  "*(n-i)+"*"*i"""


"""Entere n: 5
          
        * 
      * * * 
    * * * * * 
  * * * * * * *  
    
n= int(input("Entere n: "))
for i in range(n,0,-1):
    print(" "*(i)+"* "*(2*(n-i)-1))"""
    
"""n :5
* 
* * 
* * * 
* * * * 
* * * * * 
* * * * 
* * * 
* * 
* 
n = int(input("n :"))
for i in range(n-1,-n,-1):
    print("* "*(n-abs(i)))"""
    
    
"""
n :4
      * 
    * * 
  * * * 
* * * * 
  * * * 
    * * 
      * 
      
n = int(input("n :"))
for i in range(n-1,-n,-1):
    print("  "*(abs(i))+"* "*(n-abs(i)))"""
    
