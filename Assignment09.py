#palindrome:-Number
num = input("Enter a number: ")
if num == num[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")

#Palindrome:-String
text = input("Enter a string: ")
if text == text[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")