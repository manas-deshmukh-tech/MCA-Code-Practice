# Reverse an integer
num = int(input("Enter a number: "))
rev = 0
while num > 0:
    rem = num % 10
    rev = rev * 10 + rem
    num = num // 10
print("Reversed number:", rev)
# Palindrome number
num = int(input("Enter a number: "))
original = num
rev = 0
while num > 0:
    rem = num % 10
    rev = rev * 10 + rem
    num = num // 10
if original == rev:
    print("Palindrome")
else:
    print("Not Palindrome")
# Sum of digits
num = int(input("Enter a number: "))
total = 0
while num > 0:
    rem = num % 10
    total = total + rem
    num = num // 10
print("Sum of digits:", total)