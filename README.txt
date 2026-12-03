ARIA HAVALEH Telegram group recorder

Deploy as a Railway worker.

Required Railway Variable:
BOT_TOKEN = your Telegram bot token (keep it secret)

Optional:
TIMEZONE = Asia/Tehran

Behavior:
- Reads text messages and media captions in groups/supergroups.
- Replies directly to each member's message with the sender, Telegram user ID,
  timestamp, and the original text.
- Ignores bot messages to prevent loops.
- A normal member cannot delete a message sent by the bot; group admins/owner can.
- The bot cannot prevent the original sender or an admin from deleting the original message.
- This is a group record/receipt, not a legal determination that a transaction is valid.

Telegram setup:
- In BotFather, turn Group Privacy OFF.
- Add the bot to the group.
- Give it permission to send messages. Admin status is not required for replying,
  but can be used if the group restricts members/bots.
- Keep the token private. Never publish it in GitHub or send it in chat.

Important:
- This starter does not create a separate external database. The bot's reply in
  the Telegram group is the visible retained record. Railway must keep the worker running.
