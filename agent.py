# agent.py

import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_groq import ChatGroq
from agent_tools import TOOLS
import asyncio
load_dotenv()

# ---------------------------------------------------
# 1️⃣  CHECK API KEY
# ---------------------------------------------------

if "GROQ_API_KEY" not in os.environ:
    raise ValueError("❌ GROQ_API_KEY not found in environment variables")

# ---------------------------------------------------
# 2️⃣  INITIALIZE Groq MODEL
# ---------------------------------------------------

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.2,
)

# ---------------------------------------------------
# 3️⃣  CREATE AGENT (NO PROMPT ARGUMENT)
# ---------------------------------------------------

agent = create_agent(
    model=llm,
    tools=TOOLS,
)

# ---------------------------------------------------
# 4️⃣  INTERACTIVE LOOP
# ---------------------------------------------------

if __name__ == "__main__":
    print("🤖 Smart Web Assistant Ready!")
    print("Type 'exit' to quit.\n")

    chat_history = [
        {
            "role": "system",
            "content": """You are an intelligent web browsing assistant.
You can:
- Open websites
- Click elements
- Type into forms
- Scroll pages
- Extract text
- take scrrenshots
- process scrrenshots
CRITICAL RULES:
- Use tools only when necessary.
- Once the user request is fully completed, STOP.
- Do NOT repeat actions.
- Do NOT reopen pages unnecessarily.
- Do NOT verify the same step multiple times.
- After completing the task, respond with a normal message.
"""
        }
    ]
    async def chat():
        while True:
            user_input = input("You: ")

            if user_input.lower() in ["exit", "quit"]:
                break
            if not user_input.strip():
                continue
            # Add user message
            chat_history.append({
                "role": "user",
                "content": chat_history[0]["content"]+user_input
            })
            Max_history=6
            result = await agent.ainvoke({
                "messages": chat_history[-1]
            })

            # Extract assistant reply
            assistant_message = result["messages"][-1].content

            print("\nAssistant:", assistant_message)
            print("\n" + "-" * 50 + "\n")

            # Save assistant reply into history
            chat_history.append({
                "role": "assistant",
                "content": assistant_message
            })
    asyncio.run(chat())


























