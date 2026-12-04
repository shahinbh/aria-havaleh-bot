Aria Havaleh Bot — Render Web Service

Files:
- main.py
- requirements.txt

Render settings:
- Language: Python 3
- Branch: main
- Root Directory: leave blank
- Build Command: pip install -r requirements.txt
- Start Command: uvicorn main:api --host 0.0.0.0 --port $PORT
- Environment Variable:
  - Key: BOT_TOKEN
  - Value: your Telegram bot token (keep it private)

The app uses Render's RENDER_EXTERNAL_URL automatically and configures the Telegram webhook on startup.
