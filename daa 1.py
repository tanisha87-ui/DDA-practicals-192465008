def firstPalindrome(words):
    for word in words:
        if word == word[::-1]:
            return word
    return ""

print("1. First Palindromic String")
print(firstPalindrome(["abc", "car", "ada", "racecar", "cool"]))
print(firstPalindrome(["notapalindrome", "racecar"]))
