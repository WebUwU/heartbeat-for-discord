# 💓 heartbeat presence

> shows your real-time heart rate in discord via pulsoid — cute & simple~

---

## ✨ what it does

- connects to pulsoid via websocket and reads your live heart rate
- updates your discord rich presence with your current bpm
- cute emoji zones depending on how fast your heart is going 💙💚💛🧡❤️‍🔥
- auto-reconnects if the connection drops
- respects discord's rate limit so nothing breaks~

---

## 🛠️ setup

**1. install dependencies**
```bash
pip install -r requirements.txt
```

**2. get your pulsoid token**

→ https://pulsoid.net/ui/keys

**3. create a discord application**

→ https://discord.com/developers/applications  
create a new app, copy the **application id**

*(optional but recommended: upload an image called `heart` under rich presence → art assets)*

**4. fill in `config.json`**
```json
{
  "pulsoid_token": "your token here",
  "discord_client_id": "your app id here",
  "update_interval": 15
}
```

**5. run it~**
```bash
python heartbeat_presence.py
```

---

## 💕 heart rate zones

| bpm | emoji | vibe |
|-----|-------|------|
| 0 | 💤 | no signal |
| < 60 | 💙 | super relaxed |
| < 80 | 💚 | just chilling |
| < 100 | 💛 | in the zone |
| < 130 | 🧡 | getting excited |
| 130+ | ❤️‍🔥 | absolute chaos |

---

## 📋 requirements

- python 3.8+
- discord desktop app (must be open!)
- a pulsoid account with a heart rate monitor connected / Supportet Devises: https://blog.pulsoid.net/monitors?from=mheader

---

*made with 💓*

