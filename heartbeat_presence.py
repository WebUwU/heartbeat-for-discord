"""
💓 heartbeat presence
~~~~~~~~~~~~~~~~~~~~~
pip install pypresence websocket-client
"""

import time
import json
import threading
import websocket
from pypresence import Presence

with open("config.json") as f:
    _cfg = json.load(f)

PULSOID_TOKEN     = _cfg["pulsoid_token"]
DISCORD_CLIENT_ID = _cfg["discord_client_id"]
UPDATE_INTERVAL   = _cfg.get("update_interval", 15)

def get_heart_emoji(bpm: int) -> str:
    if bpm == 0:    return "💤"
    elif bpm < 60:  return "💙"
    elif bpm < 80:  return "💚"
    elif bpm < 100: return "💛"
    elif bpm < 130: return "🧡"
    else:           return "❤️‍🔥"

def get_bpm_label(bpm: int) -> str:
    if bpm == 0:    return "waiting for heartbeat..."
    elif bpm < 60:  return "super relaxed 💤"
    elif bpm < 80:  return "just chilling 🌿"
    elif bpm < 100: return "in the zone 🎮"
    elif bpm < 130: return "getting excited! 🎉"
    else:           return "absolute chaos!! 🔥"

current_bpm      = 0
last_discord_bpm = -1
last_update_time = 0
rpc              = None
rpc_connected    = False

def connect_discord():
    global rpc, rpc_connected
    print("🎮 connecting to discord...")
    try:
        rpc = Presence(DISCORD_CLIENT_ID)
        rpc.connect()
        time.sleep(2)
        rpc_connected = True
        print("✅ discord connected!")
    except Exception as e:
        print(f"❌ discord connection failed: {e}")
        print("   make sure discord is open!")
        rpc_connected = False

def update_discord_presence(bpm: int):
    global last_discord_bpm, last_update_time, rpc_connected

    now = time.time()
    is_first_update = last_discord_bpm == -1

    if not is_first_update:
        if bpm == last_discord_bpm:
            return
        if now - last_update_time < UPDATE_INTERVAL:
            return

    if not rpc_connected:
        connect_discord()
    if not rpc_connected:
        return

    emoji = get_heart_emoji(bpm)
    label = get_bpm_label(bpm)

    try:
        details = f"{emoji} {bpm} BPM" if bpm > 0 else "💤 no signal"
        state   = label if bpm > 0 else "waiting for heartbeat..."

        rpc.update(
            details     = details,
            state       = state,
            large_image = "heart",
            large_text  = f"heart rate: {bpm} BPM",
            small_image = "pulsoid",
            small_text  = "via pulsoid 💓",
            start       = int(time.time()),
        )

        last_discord_bpm = bpm
        last_update_time = now
        print(f"💓 updated: {details} — {state}")

    except Exception as e:
        print(f"⚠️  update failed: {e}")
        rpc_connected = False

PULSOID_WS_URL = f"wss://dev.pulsoid.net/api/v1/data/real_time?access_token={PULSOID_TOKEN}"

def on_message(ws, message):
    global current_bpm
    try:
        data = json.loads(message)
        bpm  = data.get("data", {}).get("heart_rate", 0)
        if bpm != current_bpm:
            current_bpm = bpm
            print(f"💓 heart rate: {bpm} BPM")
        update_discord_presence(bpm)
    except json.JSONDecodeError:
        pass

def on_error(ws, error):
    print(f"⚠️  websocket error: {error}")

def on_close(ws, close_status_code, close_msg):
    print(f"🔌 disconnected (code: {close_status_code})")
    print("   reconnecting in 5 seconds...")
    time.sleep(5)
    start_pulsoid()

def on_open(ws):
    print("✅ pulsoid connected! waiting for heart rate data~")

def start_pulsoid():
    ws = websocket.WebSocketApp(
        PULSOID_WS_URL,
        on_open    = on_open,
        on_message = on_message,
        on_error   = on_error,
        on_close   = on_close,
    )
    ws.run_forever(ping_interval=30, ping_timeout=10)

def main():
    print("=" * 45)
    print("  💓 heartbeat presence")
    print("=" * 45)

    if "YOUR_PULSOID_TOKEN" in PULSOID_TOKEN:
        print("\n❌ please set your pulsoid token in config.json!")
        print("   → https://pulsoid.net/ui/keys")
        return

    if "YOUR_DISCORD_APP_ID" in DISCORD_CLIENT_ID:
        print("\n❌ please set your discord app id in config.json!")
        print("   → https://discord.com/developers/applications")
        return

    connect_discord()

    print("\n🌐 connecting to pulsoid...")
    threading.Thread(target=start_pulsoid, daemon=True).start()

    print("\n✨ all good! press ctrl+c to stop~\n")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n\n👋 bye bye! clearing presence...")
        if rpc_connected and rpc:
            try:
                rpc.clear()
                rpc.close()
            except:
                pass
        print("✨ done!")

if __name__ == "__main__":
    main()
