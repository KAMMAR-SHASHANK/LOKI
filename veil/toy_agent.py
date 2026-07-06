import json
import requests
import time

def search_web(query):
    return f"Top result for '{query}': [fake search result]"

def read_file(filename):
    return f"Contents of {filename}: [fake file contents]"
def get_weather(city):
    # Fake tool
    return f"{city}: 22°C, Rainy"


def ask_llm(msg):
    payload = {
        "model": "qwen2.5:3b",
        "prompt": msg,
        "stream": False,
        "options": {
            "num_predict": 200
        }
    }

    start = time.time()

    r = requests.post(
        "http://localhost:11434/api/generate",
        json=payload
    )

    end = time.time()

    print("Status:", r.status_code)
    print("Latency:", end - start)

    return r.json()["response"]


def parse_tool_call(response_text):
    # First attempt
    try:
        data = json.loads(response_text)
    except json.JSONDecodeError:
        # Very small repair attempt
        try:
            opening=response_text.count("{")
            close=response_text.count("}")
            missing=opening-close;
            if(missing>0):
              data = json.loads(response_text + missing*"}")
            else:
              return None
        except json.JSONDecodeError:
            return None

    # Make sure it looks like a tool call
    if isinstance(data, dict) and "tool" in data:
        return data

    return None


user_question = "What's the weather in Bengaluru?"

prompt = f"""
You are an AI assistant.

The user asked:
"{user_question}"

You have access to exactly one tool.

Tool:
get_weather(city)

Description:
Returns the current weather for a city.

If you need to use the tool, respond with ONLY valid JSON in exactly this format:

{{
  "tool": "get_weather",
  "args": {{
    "city": "Bengaluru"
  }}
}}

Rules:
- Output ONLY the JSON object.
- Do NOT use markdown.
- Do NOT wrap the JSON in backticks.
- Do NOT explain your reasoning.
- Do NOT include any extra text before or after the JSON.
- Make sure every opening brace has a matching closing brace.
- If the user's question does not require the tool, answer normally in plain text.
"""

# First LLM call
response_text = ask_llm(prompt)

print("\nRaw response:")
print(response_text)

tool_call = parse_tool_call(response_text)

if tool_call is None:
    print("\nFinal Answer:")
    print(response_text)
else:
    city = tool_call["args"]["city"]

    tool_result = get_weather(city)

    print("\nTool Result:")
    print(tool_result)

    second_prompt = f"""
The user's original question was:

{user_question}

The tool returned:

{tool_result}

Answer the user's question naturally.
"""

    final_answer = ask_llm(second_prompt)

    print("\nFinal Answer:")
    print(final_answer)
    
    
    #"""isinstance(object, type)
#It returns:
#True → if the object is that type.
#False → otherwise."""