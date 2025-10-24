import easyocr
import hashlib
import cv2
from google import genai
from openai import OpenAI

reader = easyocr.Reader(['en'])
results = reader.readtext("image.png")
store_string = ""
for res in results:
    store_string += res[1]
# print(store_string)
# hashed_text = hashlib.sha256(store_string.encode()).hexdigest()

# print(hashed_text)

client = genai.Client(api_key="AIzaSyBxthXbGNdQeekxcq9nyVzDFOjXbvwDYOA")

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=f"""
Extract useful user information from this text.
Return JSON with fields: Name, Seat no., prn no., mother name, earned credits obtained in each subject.

TEXT: {store_string}
""",
)

print(response.text)

