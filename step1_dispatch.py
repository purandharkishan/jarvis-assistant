import json
from tools import open_browser, get_weather, turn_on_lights
import os

COMMAND_MAP = {
    "open_browser": lambda args: open_browser(args.get("cmd")),
    "get_weather": lambda args: get_weather(city=args.get("city"), api_key=args.get("api_key") or os.getenv("OPENWEATHER_API_KEY")),
    "turn_on_lights": lambda args: turn_on_lights(entity_id=args.get("entity_id"), ha_url=args.get("ha_url") or os.getenv("HA_URL"), ha_token=args.get("ha_token") or os.getenv("HA_TOKEN")),
}

def handle_command(cmd_name, args=None):
    args = args or {}
    fn = COMMAND_MAP.get(cmd_name)
    if not fn:
        return {"ok": False, "msg": f"Unknown command: {cmd_name}"}
    return fn(args)

if __name__ == "__main__":
    print("Jarvis step1 — type a command name and JSON args, or 'exit'")
    while True:
        s = input("command> ").strip()
        if s in ("exit", "quit"):
            break
        try:
            parts = s.split(" ", 1)
            cmd = parts[0]
            args = {}
            if len(parts) > 1:
                args = json.loads(parts[1])
            res = handle_command(cmd, args)
            print(res)
        except Exception as e:
            print("Error:", e)
