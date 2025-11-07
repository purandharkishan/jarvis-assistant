import subprocess, platform, requests, shutil, os, json
from datetime import datetime

LOGFILE = "action_log.jsonl"

def _log(action, details):
    try:
        entry = {"time": datetime.utcnow().isoformat()+"Z", "action": action, "details": details}
        with open(LOGFILE, "a") as f:
            f.write(json.dumps(entry) + "\n")
    except Exception:
        pass

def open_browser(browser_cmd=None):
    system = platform.system().lower()
    try:
        if browser_cmd:
            subprocess.Popen(browser_cmd, shell=True)
        elif system == "darwin":
            subprocess.Popen(["open", "-a", "Safari"])
        elif system == "windows":
            subprocess.Popen(["start", "chrome"], shell=True)
        else:
            if shutil.which("xdg-open"):
                subprocess.Popen(["xdg-open", "about:blank"])
            elif shutil.which("firefox"):
                subprocess.Popen(["firefox"])
            elif shutil.which("google-chrome"):
                subprocess.Popen(["google-chrome"])
            else:
                _log("open_browser", {"ok": False, "msg": "No known browser"})
                return {"ok": False, "msg": "No known browser found"}
        _log("open_browser", {"ok": True})
        return {"ok": True, "msg": "Opened browser"}
    except Exception as e:
        _log("open_browser", {"ok": False, "error": str(e)})
        return {"ok": False, "msg": str(e)}

def get_weather(city="Mumbai", api_key=None):
    api_key = api_key or os.getenv("OPENWEATHER_API_KEY")
    if not api_key:
        return {"ok": False, "msg": "No API key provided"}
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&units=metric&appid={api_key}"
    try:
        r = requests.get(url, timeout=8)
        r.raise_for_status()
        data = r.json()
        summary = {
            "city": city,
            "temp_c": data["main"]["temp"],
            "conditions": data["weather"][0]["description"]
        }
        _log("get_weather", {"ok": True, "city": city})
        return {"ok": True, "data": summary}
    except Exception as e:
        _log("get_weather", {"ok": False, "error": str(e)})
        return {"ok": False, "msg": str(e)}

def turn_on_lights(entity_id, ha_url, ha_token):
    headers = {"Authorization": f"Bearer {ha_token}", "Content-Type": "application/json"}
    url = f"{ha_url}/api/services/light/turn_on"
    payload = {"entity_id": entity_id}
    try:
        r = requests.post(url, headers=headers, json=payload, timeout=6)
        r.raise_for_status()
        _log("turn_on_lights", {"ok": True, "entity_id": entity_id})
        return {"ok": True, "msg": f"Turned on {entity_id}"}
    except Exception as e:
        _log("turn_on_lights", {"ok": False, "error": str(e)})
        return {"ok": False, "msg": str(e)}
