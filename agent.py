import json
import os
from openai import OpenAI
from dotenv import load_dotenv
from tools import calculator, get_weather

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

SYSTEM_PROMPT = """
You are a strict tool-based AI agent.

You MUST follow these rules:

1. You are ONLY allowed to use available tools
2. You are NOT allowed to answer from your own knowledge
3. If the task CANNOT be solved using tools, you MUST return:

{
  "thought": "This task cannot be completed with available tools",
  "action": "unsupported",
  "input": "This behavior is not supported by this agent"
}

4. You can call tools multiple times if needed
5. Only return "final_answer" when all required tool results are collected

Available tools:
1. calculator → for math
2. get_weather → for weather queries

Output ONLY JSON in this format:

{
  "thought": "your reasoning",
  "action": "calculator OR get_weather OR final_answer OR unsupported",
  "input": "input for tool OR final answer"
}
"""
allowed_actions = ["calculator", "get_weather", "final_answer", "unsupported"]

def run_agent(user_input):
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_input}
    ]

    for step in range(5):
        print(f"\n--- Step {step+1} ---")

        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=messages,
            temperature=0
        )

        content = response.choices[0].message.content

        try:
            parsed = json.loads(content)
        except:
            return f"❌ Invalid JSON from LLM:\n{content}"

        thought = parsed.get("thought")
        action = parsed.get("action")
        if action == "unsupported":
            return f"\n❌ {tool_input}"
        tool_input = parsed.get("input")

        print(f"🧠 Thought: {thought}")
        print(f"⚙️ Action: {action}")
        print(f"📥 Input: {tool_input}")

        if action not in allowed_actions:
            return "\n❌ Invalid action returned by agent"

        if action == "final_answer":
            return f"\n✅ Final Answer:\n{tool_input}"

        if action == "get_weather":
            result = get_weather(tool_input)

        elif action == "calculator":
            result = calculator(tool_input)

        else:
            result = "Unknown tool"

        print(f"📤 Output: {result}")

        # Feed back into conversation 
        messages.append({"role": "assistant", "content": content})
        messages.append({
            "role": "user",
            "content": f"""
Tool result: {result}

Continue reasoning. If more information is needed, call another tool.
Otherwise, return final_answer.
"""
        })

   
    return "❌ Max steps reached"