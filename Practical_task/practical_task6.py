#Create a program to reverse a string and check for a palindrome.

str = input("Enter a string: ")
reversed_str = str[::-1]
print(f"The reverse of the string is: {reversed_str}")

if str == reversed_str:
    print(f"{str} is a palindrome.")
else:
    print(f"{str} is not a palindrome.")