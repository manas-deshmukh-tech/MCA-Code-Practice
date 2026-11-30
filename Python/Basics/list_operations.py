#Creating a list
l = [10, 20, 30, 40, 50]
print("List:", l)
#Adding an element
l.append(60)
print("After append:", l)
#Removing an element
l.remove(30)
print("After remove:", l)
#Finding maximum and minimum
print("Maximum:", max(l))
print("Minimum:", min(l))
#Finding sum
print("Sum:", sum(l))
#Reversing list
l.reverse()
print("Reversed list:", l)
#Repeating list
a = [1, 2, 3]
print("Repeated list:", a * 2)
#Multiplying each element by 2
b = [1, 2, 3]
new = []
for i in b:
    new.append(i * 2)
print("Multiplied elements:", new)