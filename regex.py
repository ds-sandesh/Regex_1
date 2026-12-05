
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
text_3 = "Machine Learning Course"
result_4 = re.sub(r'\s+', '_', text_3)
print(result_4)

#Example 5 - Extract a 10 digit phone number
text_4 = "Contact: 9876543210"
result_5 = re.findall(r'\d{10}', text_4)
print(result_5)