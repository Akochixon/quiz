from telethon.sync import TelegramClient
from telethon.sessions import StringSession

API_ID   = 39784972        # my.telegram.org dan olgan
API_HASH = 'e80197d1e000c95e12ee141d38871eff'    # my.telegram.org dan olgan

with TelegramClient(StringSession(), API_ID, API_HASH) as client:
    print(client.session.save())