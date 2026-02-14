import asyncio
import logging
import os
import tempfile
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
from threading import Thread

from flask import Flask
from telegram import Bot
from telegram.error import TelegramError

# --- CONFIGURATION ---
#         
TOKEN = os.getenv('TOKEN')
CHANNEL_ID = '@dolar_hezar_tomani' #     
TIMEZONE = "Asia/Tehran"
SEND_HOUR = 21
SEND_MINUTE = 00

# Flask App for Keep-Alive (Render requires a web port to be open)
server = Flask('')

@server.route('/')
def home():
    return "Bot is running and healthy!"

def run_web_server():
    # Render      PORT  
    port = int(os.getenv('PORT', 8080))
    server.run(host='0.0.0.0', port=port)

# Logging Setup
logging.basicConfig(
    format='%(asctime)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

class IndustrialPoemBot:
    def __init__(self):
        if not TOKEN:
            raise ValueError("No TOKEN found. Please set the TOKEN environment variable.")
        self.bot = Bot(token=TOKEN)
        self.tz = ZoneInfo(TIMEZONE)
        self.state_file = "bot_state.dat"
        self.content_file = "content.txt"

    def get_poem(self) -> str:
        """Reads poem from external file."""
        try:
            with open(self.content_file, "r", encoding="utf-8") as f:
                return f.read().strip()
        except FileNotFoundError:
            return "     /        "

    def is_already_sent(self, current_date: str) -> bool:
        """Checks persistence to avoid duplicate posts."""
        if not os.path.exists(self.state_file):
            return False
        with open(self.state_file, "r") as f:
            return f.read().strip() == current_date

    def mark_as_sent_atomic(self, current_date: str):
        """Atomic write to prevent data corruption during crashes."""
        base_dir = os.path.dirname(os.path.abspath(self.state_file))
        fd, temp_path = tempfile.mkstemp(dir=base_dir)
        try:
            with os.fdopen(fd, 'w') as tmp:
                tmp.write(current_date)
            os.replace(temp_path, self.state_file)
        except Exception as e:
            if os.path.exists(temp_path):
                os.remove(temp_path)
            raise e

    async def execute_task(self):
        """Sends the poem to the channel."""
        now = datetime.now(self.tz)
        today_str = now.strftime("%Y-%m-%d")

        if self.is_already_sent(today_str):
            logger.info("Task already completed for today.")
            return

        try:
            poem = self.get_poem()
            await self.bot.send_message(chat_id=CHANNEL_ID, text=poem)
            self.mark_as_sent_atomic(today_str)
            logger.info(f"Successfully sent for {today_str}")
        except TelegramError as e:
            logger.error(f"Telegram API Error: {e}")
        except Exception as e:
            logger.error(f"Unexpected Critical Failure: {e}")

    async def run_forever(self):
        logger.info(f"Service initialized. Target: {SEND_HOUR:02d}:{SEND_MINUTE:02d}")
        while True:
            now = datetime.now(self.tz)
            target = now.replace(hour=SEND_HOUR, minute=SEND_MINUTE, second=0, microsecond=0)

            if target <= now:
                target += timedelta(days=1)

            wait_seconds = (target - now).total_seconds()
            logger.info(f"Next run in {wait_seconds/3600:.2f} hours.")
            
            await asyncio.sleep(wait_seconds)
            await self.execute_task()

if __name__ == "__main__":
    #         
    Thread(target=run_web_server, daemon=True).start()
    
    #    
    service = IndustrialPoemBot()
    try:
        asyncio.run(service.run_forever())
    except (KeyboardInterrupt, SystemExit):
        logger.info("Graceful shutdown initiated.")



