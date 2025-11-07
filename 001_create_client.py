from openai import OpenAI
from dotenv import load_dotenv
import os

# cargar las variables del .env
load_dotenv()

# leer la variable
api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=api_key)

response = client.chat.completions.create(
  model="gpt-4o-mini",
  messages=[
    {"role": "user", "content": "Explain in one paragraph why AI won’t replace developers but will replace developers who don’t use AI."}
  ]
)

print(response.choices[0].message.content)