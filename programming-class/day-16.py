
# * conversion of all number system
# ! 1.decimal to binary
# n = int(input("Enter a Num : "))
# p = 1
# bin = 0
# while n>0:
#     rem = n%2
#     bin = bin + rem*p
#     n//=2
#     p*=10
# print(bin)

# !decimal to binary using Function
# def dec_to_bin(n:int):
#     p = 1
#     bin = 0
#     while n>0:
#         rem = n%8
#         bin = bin + rem*p
#         n//=2
#         p*=10
#     print(bin)
# dec_to_bin(2)

# ! binary to decimal
# n = int(input("Enter num binary bits: "))
# decimal  = 0
# bit_value = 1
# while n>0:
#     rem = n%10
#     decimal += rem * bit_value
#     n//=10
#     bit_value *= 2
# print(f"binary to decimal {decimal}")
# ! octal to binary
# n = int(input("Enter a Num : "))
# p = 1
# oct = 0
# while n>0:
#     rem = n%8
#     oct = oct + rem*p
#     n//=8
#     p*=10
# print(oct)

# ! decimal to hexadecimal

n = int(input("enter the num : "))
hex= ""
hex_values  = '0123456789ABCDEF'
while n>0:
    rem = n%16
    hex = hex_values[rem] + hex
    n//=16
print(hex)