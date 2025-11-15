import os
import openai
from dotenv import load_dotenv

load_dotenv()
openai.api_key = os.getenv("KEY")

def ask_chatgpt(prompt, model="gpt-3.5-turbo"):
    messages = [
        {"role": "system", "content": "You are a helpful assistant who helps the user manage their to-do list."},
        {"role": "user", "content": prompt}
    ]
    response = openai.ChatCompletion.create(
        model=model,
        messages=messages,
        max_tokens=150,
        temperature=0.7
    )
    return response.choices[0].message.content.strip()
