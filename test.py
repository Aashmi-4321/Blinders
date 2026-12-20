from dotenv import load_dotenv
from google import genai

load_dotenv()               # reads your key from .env
client = genai.Client()     # finds GEMINI_API_KEY automatically

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="Say hello to Cosmos in one short sentence.",
)
print(response.text)
