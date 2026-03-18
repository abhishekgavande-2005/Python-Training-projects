s = input("Enter a string: ")

punct = '''!()-[]{};:'"\,<>./?@#$%^&*_~'''

result = ""

for ch in s:
    if ch not in punct:
        result += ch

print("Without punctuation:", result)