#NLP Assignment 1

import re
text = "On 14-03-2025, Dr. Ayesha Rahman and Prof. Daniel Chen launched the CrackSeg-XAI  project at Dhaka University to label 4850 pavement images using explainable AI.   The team spent 12 weeks collecting 3200 RGB images and 650 thermal frames, and the annotation budget reached 27500 USD by 30-06-2025. Anyone interested in joining the labeling sprint can write to ayesha.rahman@du.ac.bd or daniel.chen@research-lab.org before 05-12-2026. During testing, the model was overfitting, the GPU kept overheating, and the interns were still debugging the masking pipeline.   Please call the help desk at 9876543210 if the dashboard fails. Follow #CrackDetection #XAI #DigitalTwin #DeepLearning for weekly updates!"

#Q1: Extract all numbers
print(f"\n Q1: Extracted numbers from the text: {re.findall(r'\d+', text)}")

#Q2:Find all email addresses
print(f"\n Q2: Extracted email addresses from the text: {re.findall(r'[\w.-]+@[\w.-]+\.\w+', text)}")

#Q3: Extract words starting with capital letters.
print(f"\n Q3: Extracted words starting with capital letters from the text: {re.findall(r'\b[A-Z][a-zA-Z]*\b', text)}")

#Q4: Remove all punctuation marks from a sentence.
print(f"\n Q4: Text after removing all punctuation from the text: {re.sub(r'[^\w\s]', '', text)}")

#Q5: Replace multiple spaces with a single space.
print(f"\n Q5: Text after replacing the multiple spaces with a single space: {re.sub(r'\s+', ' ', text).strip()}")

#Q6: Extract all hashtags from social-media text.
print(f"\n Q6: Extracted hashtags from the text: {re.findall(r'#\w+', text)}")

#Q7: Find words ending with “ing”.
print(f"\n Q7: Extracted words ending with 'ing' from the text: {re.findall(r'\b\w+ing\b', text)}")

#Q8: Check whether a string contains exactly 10 digits.
print(f"\n Q8: check whether the text contains exactly 10 digitals: {bool(re.search(r'\b\d{10}\b', text))}")

#Q9: Extract dates in DD-MM-YYYY format.
print(f"\n Q9: Extracted dates in DD-MM-YYYY format from the text: {re.findall(r'\b\d{2}-\d{2}-\d{4}\b', text)}")

#Q10: Remove all numbers from a paragraph.
print(f"\n Q10: Text after removing all numbers from the text: {re.sub(r'\d+', '', text)}")