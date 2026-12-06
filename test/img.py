
import os
import json
import base64
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY environment variable is not set.")

client = Groq(api_key=my_api_key)

# Pydantic model
class TicketInfo(BaseModel):
    text: str

schema = TicketInfo.model_json_schema()

# Image path
image_path = "image.png"

# Convert image into Base64
with open(image_path, "rb") as image_file:
    encoded_image = base64.b64encode(
        image_file.read()
    ).decode("utf-8")

# System prompt
system_prompt = f"""
Act as an OCR text extractor.
Extract all visible text from the image.
Return the result in JSON format based on this schema:
{schema}
"""

# User prompt with image
messages = [
    {
        "role": "system",
        "content": system_prompt
    },
    {
        "role": "user",
        "content": [
            {
                "type": "text",
                "text": "Extract all text from this image."
            },
            {
                "type": "image_url",
                "image_url": {
                    "url": f"data:image/png;base64,{encoded_image}"
                }
            }
        ]
    }
]

# API call
response = client.chat.completions.create(
    model = "qwen/qwen3.8-27b",
    messages=messages,
    response_format={"type": "json_object"}
)

# Extract response
raw_json = response.choices[0].message.content

print("RAW RESPONSE:", raw_json)

# JSON parsing
data_file = json.loads(raw_json)

# Pydantic validation
ticket_info = TicketInfo(**data_file)

print("\nExtracted Text:")
print(ticket_info.text)
