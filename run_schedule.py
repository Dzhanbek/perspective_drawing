import asyncio
import json
import os
import re
from telethon import TelegramClient

# --- НАСТРОЙКИ ---
SCHEDULE_FILE = 'Чат для Перспективы.txt'
ACTIVE_CHATS_FILE = 'active_chats.json'

# Сопоставление имен актеров и файлов сессий (без .json)
ACTOR_MAP = {
    "АКТЕР 1": "account-1",
    "АКТЕР 2": "account-2",
    "АКТЕР 3": "account-3",
    "АКТЕР 4": "account-4",
    "АКТЕР 5": "account-5",
    "АКТЕР 6": "account-6",
    "АКТЕР 7": "account-7",
    "АКТЕР 8": "account-8",
    "АКТЕР 9": "account-9",
    "АКТЕР 10": "account-10",
    "АКТЕР 11": "account-11",
    "АКТЕР 12": "account-12",
    "АКТЕР 13": "account-13",
    "АКТЕР 14": "account-14",
    "АКТЕР 15": "account-15",
    "АКТЕР 16": "account-16",
    "ТЕХНИЧЕСКИЙ": "technical_session"
}

def get_chat_link():
    if not os.path.exists(ACTIVE_CHATS_FILE):
        return None
    with open(ACTIVE_CHATS_FILE, 'r', encoding='utf-8') as f:
        try:
            chats = json.load(f)
            if chats:
                return chats[-1]['link']
        except: pass
    return None

def parse_schedule(filepath):
    events = []
    current_day = 1
    pattern = re.compile(r'\[(\d{2}):(\d{2})\]\s+(АКТЕР\s+\d+|ТЕХНИЧЕСКИЙ)(?:\s+\([^)]+\))?:\s*(.*)')
    
    if not os.path.exists(filepath):
        return []

    with open(filepath, 'r', encoding='utf-8-sig') as f:
        for line in f:
            line = line.strip()
            if not line: continue
            if "=== ДЕНЬ" in line:
                match = re.search(r'ДЕНЬ\s+(\d+)', line)
                if match: current_day = int(match.group(1))
                continue
            
            match = pattern.match(line)
            if match:
                hour, minute, actor, text = match.groups()
                text = re.sub(r'\(.*?\)', '', text).strip()
                if text:
                    events.append({
                        'day': current_day,
                        'time': f"{hour}:{minute}",
                        'actor': actor.strip(),
                        'text': text
                    })
    return events

async def send_message_from_actor(actor_name, text, chat_link):
    session_name = ACTOR_MAP.get(actor_name)
    if not session_name:
        return False

    json_file = f"{session_name}.json"
    session_file_path = f"{session_name}.session"
    
    if not os.path.exists(json_file):
        print(f"[!] Файл {json_file} не найден. Пропускаем.")
        return False
        
    if not os.path.exists(session_file_path):
        print(f"[!] Файл {session_file_path} не найден. Пропускаем.")
        return False

    with open(json_file, 'r', encoding='utf-8') as f:
        config = json.load(f)
    
    api_id = config.get('app_id')
    api_hash = config.get('app_hash')

    if not api_id or not api_hash:
        print(f"[!] В {json_file} нет app_id или app_hash. Пропускаем.")
        return False

    client = TelegramClient(session_name, api_id, api_hash)
    
    try:
        await client.connect()
        if not await client.is_user_authorized():
            print(f"[!] {actor_name} не авторизован (сессия слетела). Пропускаем.")
            await client.disconnect()
            return False

        entity = await client.get_entity(chat_link)
        await client.send_message(entity, text)
        print(f"[+] Отправлено от {actor_name}: {text[:40]}...")
        return True
    except Exception as e:
        print(f"[x] Ошибка отправки от {actor_name}: {e}")
        return False
    finally:
        await client.disconnect()

async def main():
    chat_link = get_chat_link()
    if not chat_link:
        print("[!] Нет активного чата в active_chats.json")
        return

    events = parse_schedule(SCHEDULE_FILE)
    print(f"Найдено событий: {len(events)}. Начинаем симуляцию 1-го дня...")

    for event in events:
        if event['day'] != 1:
            continue
            
        print(f"\n[{event['time']}] {event['actor']} пишет...")
        await send_message_from_actor(event['actor'], event['text'], chat_link)
        await asyncio.sleep(3)

if __name__ == '__main__':
    asyncio.run(main())