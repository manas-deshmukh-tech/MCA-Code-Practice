#For loop
for i in range(1, 6):
    print(i)
#Print numbers from 30 to 5
for i in range(30, 0, -5):
    print(i, end=" ")
print()
#While loop
i = 1
while i <= 5:
    print(i)
    i = i + 1
#Sum of numbers from 1 to 10
total = 0
for i in range(1, 11):
    total = total + i
print("Sum:", total)
#Factorial
num = int(input("Enter a number: "))
fact = 1
for i in range(1, num + 1):
    fact = fact * i
print("Factorial:", fact)