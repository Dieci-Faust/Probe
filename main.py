import json
from client import ping
def load_settings():
    with open("config.json","r",encoding="utf-8") as f:
        return json.load(f)
def show_ping_result(settings):
    result = ping(settings)
    if result["ok"]:
        print(f"connect successful | status:{result["status"]} | elapsed_ms:{result["elapsed_ms"]}ms")
    else:
        status_text = result["status"] if result["status"] is not None else "no response"
        print(f"connect failed | status:{status_text} | elapsed_ms: {result["elapsed_ms"]} | reason: {result["error"]}")
def judge(cmd,settings):
    if cmd == "/ping":
        show_ping_result(settings)
    elif cmd == "/help":
        print("Available commands: /help,/ping,/exit")
    else:
        print("Unknown command")
def main():
    settings = load_settings()
    while True:
        cmd = input("tool> ").strip().lower()
        if not cmd:
            continue
        if cmd == "/exit":
            print("exit successful")
            break
        judge(cmd,settings)

if __name__ == "__main__":
    main()

