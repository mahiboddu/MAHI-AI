
import ollama
import json
from security_tools import analyse_login_logs

print("================================")
print("       Welcome to MAHI AI")
print("================================")
print("AI Security Assistant is ready.")
print("Type 'exit' to stop.\n")

messages = [
    {
        "role": "system",
        "content": (
            "You are MAHI AI, an AI software security assistant. "
            "Use the analyse_login_logs tool when asked to analyse "
            "login activity. Explain findings using the actual "
            "tool results. Never invent security findings. "
            "Never automatically recommend blocking an IP."
        )
    }
]

tools = [
    {
        "type": "function",
        "function": {
            "name": "analyse_login_logs",
            "description": "Analyse sample login logs and return security findings.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    }
]
# Security: only explicitly approved tools can execute
ALLOWED_TOOLS = {
    "analyse_login_logs": analyse_login_logs
}

while True:
    user_input = input("\nYou: ").strip()

    if user_input.lower() in ["exit", "quit", "bye"]:
        print("\nMAHI AI: Goodbye!")
        break

    if not user_input:
        continue

    messages.append({
        "role": "user",
        "content": user_input
    })

    try:
        response = ollama.chat(
            model="qwen3.5:4b",
            messages=messages,
            tools=tools
        )

        message = response["message"]

        
        if message.get("tool_calls"):
            messages.append(message)

            for tool_call in message["tool_calls"]:
                tool_name = tool_call["function"]["name"]

                # Reject tools that are not on the allowlist
                if tool_name not in ALLOWED_TOOLS:
                    result = {
                        "error": "Tool not permitted."
                    }
                else:
                    try:
                        result = ALLOWED_TOOLS[tool_name]()
                    except Exception as error:
                        result = {
                            "error": "Tool execution failed."
                        }

                messages.append({
                    "role": "tool",
                    "tool_name": tool_name,
                    "content": json.dumps(result, indent=2)
                })

            response = ollama.chat(
                model="qwen3.5:4b",
                messages=messages
            )

            message = response["message"]


            response = ollama.chat(
                model="qwen3.5:4b",
                messages=messages
            )

            message = response["message"]

        messages.append(message)

        print("\nMAHI AI:", message.get("content", ""))

    except Exception as error:
        print("\nError:", error)
