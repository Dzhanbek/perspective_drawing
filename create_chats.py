import asyncio
from datetime import datetime
from telethon import TelegramClient
from telethon.tl.functions.channels import CreateChannelRequest, InviteToChannelRequest, EditAdminRequest, EditPhotoRequest
from telethon.tl.functions.messages import ExportChatInviteRequest, ToggleNoForwardsRequest
from telethon.tl.types import ChatAdminRights, InputChatUploadedPhoto
import os
import json
import firebase_admin
from firebase_admin import credentials, firestore

API_ID = int(__import__("os").environ["TELEGRAM_API_ID"])
API_HASH = __import__("os").environ["TELEGRAM_API_HASH"]
BOTS_TO_ADD = ['@Vitruviy_RU_bot', '@Vitruviy_EN_bot', '@Vitruviy_ES_bot']
CHAT_DESCRIPTION = "Welcome to the architectural drawing marathon!"
PINNED_MESSAGE = "👋 **Welcome! / Добро пожаловать! / ¡Bienvenidos!**\n\n📌 Here you will find lessons, workbooks, and discussions."
PDF_PATHS = ['pdfs/workbook_ru.pdf', 'pdfs/workbook_en.pdf', 'pdfs/workbook_es.pdf']
INTRO_VIDEOS = ['videos/intro/intro_ru.mp4', 'videos/intro/intro_en.mp4', 'videos/intro/intro_es.mp4']

if not firebase_admin._apps:
    cred = credentials.Certificate('serviceAccountKey.json')
    firebase_admin.initialize_app(cred)
db = firestore.client()

creator_client = TelegramClient('technical_session', API_ID, API_HASH)

async def create_daily_chat():
    today_str = datetime.now().strftime("%d.%m")
    today_iso = datetime.now().strftime("%Y-%m-%d")
    
    # --- ПРОВЕРКА НА ДУБЛИКАТ ---
    active_chats = []
    if os.path.exists('active_chats.json'):
        with open('active_chats.json', 'r') as f:
            try:
                active_chats = json.load(f)
            except: pass
            
    for chat in active_chats:
        if chat.get("date") == today_iso:
            print(f"\n[!] Чат на сегодня ({today_str}) уже создан! Дубликат не нужен.")
            return 
    # -----------------------------

    print(f"\n[{datetime.now().strftime('%H:%M')}] Создаю новый чат на {today_str}...")
    
    cover_path = 'cover.jpg' 
    
    async with creator_client:
        # 1. Создаем чат
        created_chat = await creator_client(CreateChannelRequest(
            title=f'Drawing Marathon | {today_str}',
            about=CHAT_DESCRIPTION,
            megagroup=True
        ))
        chat_entity = created_chat.chats[0]
        await asyncio.sleep(2)
        
        # 2. Защита и Аватарка
        try:
            await creator_client(ToggleNoForwardsRequest(peer=chat_entity, enabled=True))
            if os.path.exists(cover_path):
                uploaded_photo = await creator_client.upload_file(cover_path)
                await creator_client(EditPhotoRequest(channel=chat_entity, photo=InputChatUploadedPhoto(uploaded_photo)))
        except Exception as e: print(f"Ошибка оформления: {e}")

        # 3. Боты
        for bot_username in BOTS_TO_ADD:
            try:
                bot_entity = await creator_client.get_input_entity(bot_username)
                await creator_client(InviteToChannelRequest(channel=chat_entity, users=[bot_entity]))
                admin_rights = ChatAdminRights(change_info=True, post_messages=True, edit_messages=True, delete_messages=True, ban_users=True, invite_users=True, pin_messages=True)
                await creator_client(EditAdminRequest(channel=chat_entity, user_id=bot_entity, admin_rights=admin_rights, rank='Bot'))
            except Exception as e: print(f"Ошибка бота: {e}")

        # 4. Приветствие и PDF
        msg = await creator_client.send_message(chat_entity, PINNED_MESSAGE)
        await creator_client.pin_message(chat_entity, msg.id, notify=True)
        
        for pdf in PDF_PATHS:
            if os.path.exists(pdf):
                try:
                    await creator_client.send_file(chat_entity, pdf, force_document=True)
                    print(f"  [+] Отправлен PDF: {pdf}")
                except Exception as e:
                    print(f"  [x] Ошибка PDF {pdf}: {e}")

        # 5. Отправка приветственных видео (Intro)
        intro_caption = "🎥 **Intro / Введение / Introducción**\n\nWatch this short video before we start. / Посмотрите короткое видео перед началом. / Miren este video corto antes de comenzar."
        for video in INTRO_VIDEOS:
            if os.path.exists(video):
                try:
                    print(f"  [~] Отправка приветственного видео {video}...")
                    await creator_client.send_file(
                        chat_entity, 
                        video, 
                        caption=intro_caption,
                        force_document=False
                    )
                    print(f"  [+] Отправлено видео: {video}")
                    await asyncio.sleep(5) # Пауза между видео
                except Exception as e:
                    print(f"  [x] Ошибка видео {video}: {e}")

        # 6. Получаем инвайт-ссылку
        invite_link_obj = await creator_client(ExportChatInviteRequest(peer=chat_entity))
        link = invite_link_obj.link
        print(f"  [+] Ссылка получена: {link}")

    # 7. Обновляем Firebase (новая ссылка для новых людей)
    db.collection('marathon_links').document('current').set({'RU': link, 'EN': link, 'ES': link})
    print("  [+] Ссылки обновлены в Firebase")
    
    # 8. Сохраняем чат в локальную базу
    active_chats.append({
        "date": today_iso,
        "link": link,
        "title": f'Drawing Marathon | {today_str}'
    })
    
    with open('active_chats.json', 'w') as f:
        json.dump(active_chats, f, ensure_ascii=False, indent=4)
    print("  [+] Данные о чате сохранены в active_chats.json")

if __name__ == '__main__':
    asyncio.run(create_daily_chat())