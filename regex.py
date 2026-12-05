
#Example 1 - Extract all numbers
import re
text = "I have 25 books and 10 pens."
result = re.findall(r'\d+', text)
print(result)

#Example 2 - Extract  words
result_2 = re.findall(r'\w+', text)
print(result_2)

#Example 3 - Find an email address
text_2 = "Contact us at student@gmail.com"
pattern = r'[\w.-]+@[\w.-]+\.\w+'
result_3 = re.findall(pattern, text_2)
print(result_3)

#Example 4 - Replace spaces with underscore 
