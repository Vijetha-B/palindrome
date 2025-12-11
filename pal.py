def is_palindrome(s):
    # Remove spaces and convert to lowercase for consistency
    s = s.replace(" ", "").lower()
    # Check if string is equal to its reverse
    return s == s[::-1]

# Input from user
text = input("Enter a word or phrase: ")

if is_palindrome(text):
    print(f"'{text}' is a palindrome!")
else:
    print(f"'{text}' is not a palindrome.")
