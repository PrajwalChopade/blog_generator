from agent import run_agent

def write_blog(topic: str):
    return run_agent(f"Write a detailed blog about {topic}")