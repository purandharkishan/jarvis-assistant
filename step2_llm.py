import os
import json
from tools import open_browser, get_weather, turn_on_lights
import openai

openai.api_key = os.getenv("OPENAI_API_KEY")

FUNCTION_DEFINITIONS = [
    {
        "name": "open_browser",
        "description": "Open the user's browser or run a browser command",
        "parameters": {
            "type": "object",
            "properties": {"cmd": {"type": "string", "description": "Optional shell command"}}
        }
    },
    {
        "name": "get_weather",
        "description": "Get current weather for a city",
        "parameters": {
            "type": "object",
            "properties": {"city": {"type": "string"}, "api_key": {"type": "string"}}
        }
    },
    {
        "name": "turn_on_lights",
        "description": "Turn on a light via Home Assistant",
        "parameters": {
            "type": "object",
            "properties": {"entity_id": {"type": "string"}, "ha_url": {"type": "string"}, "ha_token": {"type": "string"}}
        }
    }
]

def call_function(name, args):
    if name == "open_browser":
        return open_browser(args.get("cmd"))
    if name == "get_weather":
        return get_weather(city=args.get("city"), api_key=args.get("api_key"))
    if name == "turn_on_lights":
        return turn_on_lights(entity_id=args.get("entity_id"), ha_url=args.get("ha_url") or os.getenv("HA_URL"), ha_token=args.get("ha_token") or os.getenv("HA_TOKEN"))
    return {"ok": False, "msg": "Unknown function"}

def ask_llm_and_execute(user_text):
    system_prompt = ("You are JARVIS. Use the available functions for actions. "
                     "For sensitive actions (locks, bank transfers, deleting data) always ask for confirmation.")
    messages = [{"role":"system","content":system_prompt}, {"role":"user","content":user_text}]
    resp = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=messages,
        functions=FUNCTION_DEFINITIONS,
        function_call="auto",
        temperature=0.0,
    )
    message = resp["choices"][0]["message"]
    if message.get("function_call"):
        fname = message["function_call"]["name"]
        fargs = json.loads(message["function_call"].get("arguments") or "{}")
        print("LLM -> function:", fname, fargs)
        result = call_function(fname, fargs)
        # send function result back to LLM for final textual reply
        followup = messages + [{"role":"assistant","content":None,"function_call":message["function_call"]}, {"role":"function","name":fname,"content":json.dumps(result)}]
        final = openai.ChatCompletion.create(model="gpt-4o-mini", messages=followup, temperature=0.0)
        return final["choices"][0]["message"]["content"], result
    else:
        return message.get("content"), None

if __name__ == "__main__":
    print("Jarvis step2 — ask in plain English (type 'quit' to exit)")
    while True:
        text = input("you> ")
        if text in ("quit","exit"):
            break
        try:
            reply, result = ask_llm_and_execute(text)
            print("assistant:", reply)
            if result is not None:
                print("action result:", result)
        except Exception as e:
            print("Error:", e)
