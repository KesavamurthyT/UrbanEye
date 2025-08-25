import google.generativeai as genai
import os
from PIL import Image

# ⚠️ Replace with your *new* regenerated API key

from dotenv import load_dotenv

load_dotenv() # Load environment variables from .env file
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))


# Load billboard image
image = Image.open("billboard.jpeg")  # Make sure this image is in the same folder

# Initialize Gemini Vision model (fast & free tier)
model = genai.GenerativeModel("gemini-1.5-flash")

# Ask Gemini to extract only the registration number
prompt = "Extract the registration number shown on this billboard image. Return only the number.if not available give description about the image and say how much sure it is a billboard"

response = model.generate_content([prompt, image])

print("Extracted Registration Number:", response.text.strip())
