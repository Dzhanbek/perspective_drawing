import asyncio
import json
import os
from datetime import datetime, time
from telethon import TelegramClient
import firebase_admin
from firebase_admin import credentials, firestore

API_ID = int(__import__("os").environ["TELEGRAM_API_ID"])
API_HASH = __import__("os").environ["TELEGRAM_API_HASH"]
SESSION_NAME = 'technical_session'

if not firebase_admin._apps:
    cred = credentials.Certificate('serviceAccountKey.json')
    firebase_admin.initialize_app(cred)
db = firestore.client()

# Тексты Технического аккаунта (по дням и времени)
SCHEDULE = {
    1: {
        "09:00": "👋 Welcome everyone to the perspective marathon! Here you will find workbooks. Print them on A4 in landscape orientation.",
        "09:15": "I'm sure you appreciated the 3D model that explains the structure of perspective. But much remained unclear, right? Today you will glue a paper model together. The 1st lesson will appear here soon.",
        "09:30": "While we wait, let's get to know each other. Tell us where you are from!",
        "13:00": "Guys, you've probably all tried something before. Show us your previous works!",
        "15:00": "Is everyone ready? Printed the workbooks? We start in an hour! You will need glue, scissors, a ruler, and a pen. Colored pencils or markers optional.",
        "16:00": "🎥 **Lesson 1 is here!** Watch the video, complete the tasks, and share your results in this chat!"
    },
    2: {
        "09:00": "Good morning everyone. I see your works. You are great fellows. Today we have a new model — a pop-up card. It will help you understand perspective with one vanishing point.",
        "15:00": "Is everyone ready? Lesson 2 starts in an hour!",
        "16:00": "🎥 **Lesson 2 is here!** Watch the video and share your results!"
    },
    3: {
        "09:00": "You had a great time yesterday. You made a pop-up card and understood how perspective works with one vanishing point. Today we will learn about perspective with two vanishing points!",
        "15:00": "Lesson 3 starts in an hour!",
        "16:00": "🎥 **Lesson 3 is here!** Don't forget to share your work. Tomorrow something interesting awaits you!"
    },
    4: {
        "09:00": "Welcome everyone. You participated in a unique marathon. I hope perspective has become clearer for you. Tomorrow this chat will cease to exist. If you want to continue, follow the link to the next stage (link to landing page). And today you will have a bonus lesson on interior perspective!",
        "16:00": "🎥 **Bonus Lesson is here!**"
    }
}

async def run_director():
    print(f"[{datetime.now().strftime('%H:%M')}] Режиссер запущен...")
    client = TelegramClient(SESSION_NAME, API_ID, API_HASH)
    await client.start()

    sent_messages = set() # Чтобы не отправлять одно и то же дважды

    while True:
        if not os.path.exists('active_chats.json'):
            await asyncio.sleep(60)
            continue

        with open('active_chats.json', 'r') as f:
            active_chats = json.load(f)

        now = datetime.now()
        current_time_str = now.strftime("%H:%M")
        today = now.date()

        for chat in active_chats:
            chat_date = datetime.strptime(chat["date"], "%Y-%m-%d").date()
            day_number = (today - chat_date).days + 1
            
            if day_number in SCHEDULE:
                # Проверяем, есть ли сообщение на это время
                if current_time_str in SCHEDULE[day_number]:
                    msg_key = f"{chat['link']}_{current_time_str}"
                    
                    if msg_key not in sent_messages:
                        try:
                            entity = await client.get_entity(chat["link"])
                            text = SCHEDULE[day_number][current_time_str]
                            await client.send_message(entity, text)
                            print(f"  [+] Отправлено в {chat['title']} на {current_time_str}")
                            sent_messages.add(msg_key)
                        except Exception as e:
                            print(f"  [x] Ошибка: {e}")

        await asyncio.sleep(30) # Проверяем каждые 30 секунд

if __name__ == '__main__':
    asyncio.run(run_director())