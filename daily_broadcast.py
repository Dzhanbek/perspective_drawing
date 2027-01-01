import asyncio
import os
from datetime import datetime
from telethon import TelegramClient
import firebase_admin
from firebase_admin import credentials, firestore

API_ID = int(__import__("os").environ["TELEGRAM_API_ID"])
API_HASH = __import__("os").environ["TELEGRAM_API_HASH"]
SESSION_NAME = 'technical_session' # Аккаунт преподавателя

if not firebase_admin._apps:
    cred = credentials.Certificate('serviceAccountKey.json')
    firebase_admin.initialize_app(cred)
db = firestore.client()

def get_firebase_data():
    doc = db.collection('marathon_links').document('current').get()
    if doc.exists:
        return doc.to_dict()
    return None

def get_current_day(start_date_str):
    if not start_date_str: return 1 
    try:
        start_date = datetime.strptime(start_date_str, "%Y-%m-%d").date()
        today = datetime.now().date()
        delta = (today - start_date).days
        day_number = delta + 1
        if day_number < 1: return 1
        if day_number > 4: return 4
        return day_number
    except Exception as e:
        return 1

# Тексты для видео (на 3-х языках)
VIDEO_CAPTIONS = {
    'RU': "🎥 **Урок {day}: Новая тема!**\n\nСмотрите видео, выполняйте задания в рабочей тетради и делитесь результатами в этом чате!",
    'EN': "🎥 **Lesson {day}: New topic!**\n\nWatch the video, complete the tasks in your workbook, and share your results in this chat!",
    'ES': "🎥 **Lección {day}: ¡Nuevo tema!**\n\n¡Mira el video, completa las tareas en tu libro de trabajo y comparte tus resultados en este chat!"
}

async def broadcast_video():
    print(f"[{datetime.now().strftime('%H:%M')}] Запуск рассылки видео...")
    
    client = TelegramClient(SESSION_NAME, API_ID, API_HASH)
    await client.start()
    
    data = get_firebase_data()
    if not data:
        print("Данные Firebase не найдены.")
        await client.disconnect()
        return

    start_date = data.get('start_date')
    current_day = get_current_day(start_date)
    print(f"Сегодня {current_day}-й день марафона.")
    
    if current_day > 4:
        print("Марафон завершен. Рассылка остановлена.")
        await client.disconnect()
        return

    # Берем ссылку (она одна на все ключи)
    link = data.get('RU') or data.get('EN')
    if not link:
        print("Ссылка на чат не найдена в Firebase!")
        await client.disconnect()
        return

    try:
        entity = await client.get_entity(link)
        print(f"Найден чат: {entity.title}")
        
        # Отправляем 3 видео (RU, EN, ES)
        for lang in ['RU', 'EN', 'ES']:
            video_path = f"videos/day{current_day}/lesson_{lang.lower()}.mp4"
            
            if os.path.exists(video_path):
                try:
                    print(f"  [~] Отправка {lang} видео...")
                    caption = VIDEO_CAPTIONS[lang].format(day=current_day)
                    await client.send_file(
                        entity, 
                        video_path, 
                        caption=caption,
                        force_document=False 
                    )
                    print(f"  [+] {lang} видео отправлено.")
                    await asyncio.sleep(5) # Пауза между видео
                except Exception as e:
                    print(f"  [x] Ошибка {lang} видео: {e}")
            else:
                print(f"  [!] Файл {video_path} не найден.")

    except Exception as e:
        print(f"  [x] Ошибка при поиске чата: {e}")

    await client.disconnect()
    print("Рассылка завершена.")

if __name__ == '__main__':
    asyncio.run(broadcast_video())