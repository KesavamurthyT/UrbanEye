import google.generativeai as genai
import os
import json
from PIL import Image
import firebase_admin
from firebase_admin import credentials, firestore
from dotenv import load_dotenv
import re

# Load environment variables
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# 🔥 Firebase setup
cred = credentials.Certificate("serviceAccountKey.json")  # path to your Firebase service account key
firebase_admin.initialize_app(cred)
db = firestore.client()

# Load billboard image
image = Image.open("billboard.jpeg")

# Initialize Gemini Vision model
model = genai.GenerativeModel("gemini-1.5-flash")

# Ask Gemini for JSON response
prompt = """
Analyse this billboard image and return a JSON object with:
- registration_number (string or null if not found)
- description (string)
- confidence (0–100 integer)
- spam_likelihood (0–100 integer, how likely it is spam)
- abusive_or_false_likelihood (0–100 integer, how likely it has abusive/false content)
- false_info_likelihood (0–100 integer, how likely it is false information)
- estimated_height_m (integer, estimated height in meters)
- estimated_width_m (integer, estimated width in meters)

Respond ONLY in valid JSON.
"""

response = model.generate_content([prompt, image])
raw_output = response.text.strip()

# Clean response (remove ```json ... ```)
cleaned = re.sub(r"^```json|```$", "", raw_output, flags=re.MULTILINE).strip()

try:
    data = json.loads(cleaned)
    print("✅ Parsed JSON:", data)

    # Save to Firestore
    doc_ref = db.collection("billboard_analysis").add(data)
    print("📌 Saved to Firestore with ID:", doc_ref[1].id)

except Exception as e:
    print("❌ Failed to parse JSON. Raw output:")
    print(raw_output)
    print("Error:", e)
