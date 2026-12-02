# Number Series:

# even num series
"""number = int(input('Enter The number : '))
for i in range(1,number+1):
    print(i,end=" ")"""
    
"""number = int(input('Enter The number : '))
for i in range(1,2*number+1):
    if i%2==0:
        print(i,end=" ")"""
"""n = int(input("Enter the num : "))
for i in range(1,2*n+1,2):
    print(i,end=" ")"""
"""    
Enter the num : 3
1 4 9  
n = int(input("Enter the num : "))
for i in range(1,n+1):
    print(i**2,end=" ")
print()"""

"""
Enter the num : 4
7 5 3 1 
n = int(input("Enter the num : "))
for i in range(2*n-1,0,-2):
    print(i,end=" ")
print()
"""
"""n = int(input("Enter the num : "))
for i in range(2*n,1,-2):
    print(i,end=" ")
print()"""

"""Q. Even odd Even odd.
Enter the num : 5
2 1 4 3 6 
n = int(input("Enter the num : "))
even,odd = 2,1
for i in range(n):
   if i%2 ==0:
       print(i+2,end=" ")
   else:
       print(i,end=" ")
print()"""

# fibonanci series
n =int(input("enter num : ")) 
a,b = 0,1 
for i in range(5):
    print(a,end=" ")
    c = a+b
    a = b
    b = c
print()