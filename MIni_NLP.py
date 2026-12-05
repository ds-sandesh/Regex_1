import re
text = "Hello!!!, I am learning NLP in 2026. #Python"

text = text.lower()                       #Convert the text to Lowercase
text = re.sub(r'https?://\s+', '', text)  #Remove URLs
text = re.sub(r'\d+', '', text)           #Remove numbers
text = re.sub(r'[^\w\s]', '', text)       #Remove Punctuation
text = re.sub(r'\s+', ' ', text).strip()  #Remove extra spaces

print(text)
