import firebase_admin
from firebase_admin import credentials, db
import time
import re

DB_URL = 'https://perspective-marathones-default-rtdb.europe-west1.firebasedatabase.app'
CRED_FILE = 'serviceAccountKey.json'
SCHEDULE_FILE = 'Чат для Перспективы.txt'

if not firebase_admin._apps:
    cred = credentials.Certificate(CRED_FILE)
    firebase_admin.initialize_app(cred, {'databaseURL': DB_URL})

# --- СЛОВАРЬ С РЕАЛЬНЫМИ ИМЕНАМИ ---
ACTOR_NAMES = {
    "АКТЕР 1": "Таня",
    "АКТЕР 2": "Деклан",
    "АКТЕР 3": "Кларабель",
    "АКТЕР 4": "Саманта",
    "АКТЕР 5": "Алена",
    "АКТЕР 6": "Катрин",
    "АКТЕР 7": "Нада",
    "АКТЕР 8": "Мартина",
    "АКТЕР 9": "Клио",
    "АКТЕР 10": "Зай",
    "АКТЕР 11": "Каролина",
    "АКТЕР 12": "Сэм",
    "АКТЕР 13": "Нуж",
    "АКТЕР 14": "Нилам",
    "АКТЕР 15": "Джоанна",
    "АКТЕР 16": "Энтони",
    "ТЕХНИЧЕСКИЙ": "Джанбек"
}

def get_latest_room_id():
    ref = db.reference('rooms')
    rooms = ref.order_by_child('created_at').limit_to_last(1).get()
    if rooms:
        return list(rooms.keys())[0]
    return 'default'

def parse_schedule(filepath):
    events = []
    current_day = 1
    pattern = re.compile(r'\[(\d{2}):(\d{2})\]\s+(АКТЕР\s+\d+|ТЕХНИЧЕСКИЙ)(?:\s+\([^)]+\))?:\s*(.*)')
    image_pattern = re.compile(r'\[КАРТИНКА:\s*(day\d+/image \d+\.jpg)\]')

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
                
                images = image_pattern.findall(text)
                clean_text = image_pattern.sub('', text).strip()
                clean_text = re.sub(r'\(.*?\)', '', clean_text).strip()
                
                if clean_text or images:
                    events.append({
                        'day': current_day, 
                        'actor': actor.strip(), 
                        'text': clean_text,
                        'images': images
                    })
    return events

def main():
    room_id = get_latest_room_id()
    print(f"Найдена актуальная комната: {room_id}")
    
    events = parse_schedule(SCHEDULE_FILE)
    day1_events = [e for e in events if e['day'] == 1]
    
    print(f"Очищаем комнату от старых сообщений...")
    ref = db.reference(f'chats/{room_id}')
    ref.delete()
    
    print(f"Начинаем симуляцию 1-го дня ({len(day1_events)} сообщений)...")

    for event in day1_events:
        # Подставляем реальное имя из словаря
        author = ACTOR_NAMES.get(event['actor'], event['actor'])
        
        msg_data = {
            'author': author,
            'text': event['text'],
            'timestamp': int(time.time() * 1000)
        }
        
        if event['images']:
            msg_data['images'] = event['images']
        
        ref.push(msg_data)
        print(f"[+] {author}: {event['text'][:30]}... (Картинок: {len(event['images'])})")
        time.sleep(3)

    print("\nСимуляция завершена! Обнови страницу в браузере.")

if __name__ == '__main__':
    main()