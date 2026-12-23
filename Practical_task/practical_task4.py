#Develop a program to find the largest among three numbers.
a = int(input("Enter first number: "))
b = int(input("Enter second number: ")) 
c = int(input("Enter third number: "))

max_number = max(a, b, c)
print("The largest number among", a, ",", b, "and", c, "is:", max_number)