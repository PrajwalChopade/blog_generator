import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

llm = ChatOpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
    model="meta-llama/llama-3-8b-instruct",
    temperature=0.7,
    default_headers={
        "HTTP-Referer": "http://localhost:3000",   # required by openrouter
        "X-Title": "AI Blog Agent"
    }
)
