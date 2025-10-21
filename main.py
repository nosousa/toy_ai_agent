import os, sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

args = sys.argv[1:]
if not args:
    sys.exit(1)

user_prompt = " ".join(args)

api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

messages = [
    types.Content(role="user", parts=[types.Part(text=user_prompt)]),
]

response = client.models.generate_content(
    model="gemini-2.0-flash-001",
    contents=messages
)

print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
print(response.text)


