
# agent.py
import os
from openai import OpenAI
from dotenv import load_dotenv

from profile import get_profile, get_links, get_projects, get_cv

# Load env vars
load_dotenv(override=True)

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Load system prompt
with open("system_prompt.txt", "r", encoding="utf-8") as f:
    SYSTEM_PROMPT = f.read()

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_profile",
            "description": "Get Promise's basic profile"
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_projects",
            "description": "Get Promise's projects"
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_cv",
            "description": "Download Promise's CV"
        }
    }
]


def chat_with_agent(user_input: str) -> str:
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_input}
    ]

    response = client.chat.completions.create(
        model="gpt-4.1",
        messages=messages,
        tools=TOOLS
    )

    msg = response.choices[0].message

    if msg.tool_calls:
        tool_call = msg.tool_calls[0]
        tool_name = tool_call.function.name

        if tool_name == "get_profile":
            result = get_profile()
        elif tool_name == "get_links":
            result = get_links()
        elif tool_name == "get_projects":
            result = get_projects()
        elif tool_name == "get_cv":
            result = get_cv()
        else:
            result = "Unknown tool"

        messages.append(msg)
        messages.append({
            "role": "tool",
            "tool_call_id": tool_call.id,
            "name": tool_name,
            "content": str(result)
        })

        final_response = client.chat.completions.create(
            model="gpt-4.1",
            messages=messages
        )

        return final_response.choices[0].message.content

    return msg.content
