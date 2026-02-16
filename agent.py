from llm import llm
from tools import search_internet

SYSTEM_PROMPT = """
You are an AI research assistant and blog writer.

You can:
1) Think about what to do
2) Search internet if needed
3) Then write a blog

Follow this format strictly:

Thought: what you think
Action: search OR write
Action Input: what to search (if search)

When enough information is gathered:

Final Answer: full blog article
"""


def run_agent(user_query):

    scratchpad = ""
    
    for _ in range(5):   # max reasoning steps

        prompt = f"""
{SYSTEM_PROMPT}

User Question: {user_query}

Previous steps:
{scratchpad}
"""

        response = llm.invoke(prompt).content
        print("\nLLM:", response)

        # -------- parse response --------
        if "Final Answer:" in response:
            return response.split("Final Answer:")[1]

        if "Action: search" in response:
            query = response.split("Action Input:")[1].strip()

            observation = search_internet(query)

            scratchpad += f"""
{response}
Observation: {observation}
"""

    return "Failed to complete task"
