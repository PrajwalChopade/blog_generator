from tavily import TavilyClient
import os

client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

def search_internet(query: str):
    results = client.search(query=query, max_results=5)
    texts = []

    for r in results["results"]:
        texts.append(r["content"])

    return "\n".join(texts)
