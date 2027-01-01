import asyncio
import json
import os
import random
import glob
from datetime import datetime
from telethon import TelegramClient
from telethon.tl.functions.messages import SendReactionRequest
from telethon.tl.types import ReactionEmoji

# Импортируем только наш файл с профилями актеров
import actors

async def process_account(acc_file, active_chats):
    with open(acc_file, 'r', encoding='utf-8') as f:
        config = json.load(f)
        
    client = TelegramClient(acc_file.replace('.json', ''), config['app_id'], config['app_hash'])
    await client.connect()
    
    if not await client.is_user_authorized():
        await client.disconnect()
        return

    acc_name = acc_file.replace('.json', '') # Например, "account-1"
    
    now = datetime.now()
    current_hour = now.hour
    today = now.date()

    for chat in active_chats:
        chat_date = datetime.strptime(chat["date"], "%Y-%m-%d").date()
        day_number = (today - chat_date).days + 1
        
        if day_number > 5 or day_number < 1:
            continue

        try:
            entity = await client.get_entity(chat["link"])
            
            # --- ЛОГИКА ПО ВРЕМЕНИ ---
            
            # 1. Знакомство (с 09:00 до 12:00)
            if 9 <= current_hour < 12:
                if acc_name in actors.ACTORS and day_number in actors.ACTORS[acc_name]:
                    texts = actors.ACTORS[acc_name][day_number]
                    if texts:
                        text = random.choice(texts)
                        await client.send_message(entity, text)
                        print(f"  [+] {acc_name} [Знакомство] -> {text[:30]}...")
            
            # 2. Старые работы (с 13:00 до 15:00) - КАРТИНКИ ИЗ day0
            elif 13 <= current_hour < 15:
                day_dir = os.path.join("images", "day0")
                if os.path.exists(day_dir):
                    images = [f for f in os.listdir(day_dir) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
                    if images:
                        img_path = os.path.join(day_dir, random.choice(images))
                        if acc_name in actors.IMAGE_CAPTIONS:
                            caption = random.choice(actors.IMAGE_CAPTIONS[acc_name])
                        else:
                            caption = "Вот моя работа."
                        await client.send_file(entity, img_path, caption=caption)
                        print(f"  [+] {acc_name} [Старые работы] -> Картинка")

            # 3. Готовность (с 15:00 до 16:00)
            elif 15 <= current_hour < 16:
                texts = ["Готов!", "Все распечатал.", "Ножницы и клей на столе.", "Жду урок!"]
                await client.send_message(entity, random.choice(texts))
                print(f"  [+] {acc_name} [Готовность]")
            
            # 4. Выкладывание работ после урока (с 17:00 до 22:00)
            elif 17 <= current_hour < 22:
                day_dir = os.path.join("images", f"day{day_number}")
                if os.path.exists(day_dir):
                    images = [f for f in os.listdir(day_dir) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
                    if images:
                        img_path = os.path.join(day_dir, random.choice(images))
                        if acc_name in actors.IMAGE_CAPTIONS:
                            caption = random.choice(actors.IMAGE_CAPTIONS[acc_name])
                        else:
                            caption = "Вот моя работа."
                        await client.send_file(entity, img_path, caption=caption)
                        print(f"  [+] {acc_name} [Работа] -> Картинка")
            
            # 5. Ночь (с 22:00 до 09:00) - только реакции
            else:
                messages = await client.get_messages(entity, limit=1)
                if messages:
                    last_msg = messages[0]
                    reaction = random.choice(['👍', '❤️', '🔥'])
                    await client(SendReactionRequest(peer=entity, msg_id=last_msg.id, reaction=[ReactionEmoji(emoticon=reaction)]))
                    print(f"  [+] {acc_name} [Ночь] -> Реакция")
            
            # Небольшая пауза между действиями для одного аккаунта
            await asyncio.sleep(random.randint(10, 30))
            
        except Exception as e:
            print(f"  [x] Ошибка отправки в {chat['title']}: {e}")

    await client.disconnect()

async def main():
    print("Запуск актеров по сценарию (по часам)...")
    account_files = glob.glob('account-*.json')
    
    if not account_files:
        print("Аккаунты не найдены!")
        return

    while True:
        if not os.path.exists('active_chats.json'):
            await asyncio.sleep(60)
            continue

        with open('active_chats.json', 'r') as f:
            try:
                active_chats = json.load(f)
            except:
                active_chats = []

        if not active_chats:
            await asyncio.sleep(60)
            continue

        for acc_file in account_files:
            await process_account(acc_file, active_chats)
        
        # Пауза перед следующей волной (каждые 10-20 минут)
        wait_time = random.randint(600, 1200) 
        print(f"\nОжидание {wait_time // 60} минут до следующей волны...")
        await asyncio.sleep(wait_time)

if __name__ == '__main__':
    asyncio.run(main())