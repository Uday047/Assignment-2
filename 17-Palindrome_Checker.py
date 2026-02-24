# Palindrome Checker

text = input("Enter a word/number: ")

original = text
reversed_text = text[::-1]

print("Original:", original)
print("Reversed:", reversed_text)

# Ignore case for comparison
if text.lower() == reversed_text.lower():
    print("Result:  a palindrome")
else:
    print("Result:  not  a palindrome")