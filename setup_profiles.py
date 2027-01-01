import asyncio
import json
import glob
import os
import random
from telethon import TelegramClient
from telethon.tl.functions.account import UpdateProfileRequest
from telethon.tl.functions.photos import UploadProfilePhotoRequest, DeletePhotosRequest

# --- Базы данных для профилей ---
NAMES = [
    ("Алексей", "Смирнов"), ("Мария", "Иванова"), ("Дмитрий", "Козлов"),
    ("Анна", "Петрова"), ("Иван", "Сидоров"), ("Елена", "Морозова"),
    ("Сергей", "Волков"), ("Ольга", "Соколова"), ("Андрей", "Лебедев")
]

BIOS = [
    "Люблю рисовать и архитектуру. Всегда учусь чему-то новому.",
    "Марафон по перспективе — отличный старт! 🎨",
    "Художник-любитель. Изучаю Urban Sketching.",
    "Архитектура, скетчи, путешествия. Здесь чтобы прокачать скилл.",
    "Просто хочу научиться красиво рисовать города 🏙️",
    "Творческий человек в поисках вдохновения."
]

AVATARS_DIR = "avatars"

async def setup_account(json_file):
    print(f"\n--- Настройка профиля: {json_file} ---")
    
    with open(json_file, 'r', encoding='utf-8') as f:
        config = json.load(f)
        
    client = TelegramClient(json_file.replace('.json', ''), config['app_id'], config['app_hash'])
    await client.connect()
    
    if not await client.is_user_authorized():
        print("  [!] Сессия не авторизована. Пропускаем.")
        await client.disconnect()
        return

    # 1. Выбираем случайные данные
    first_name, last_name = random.choice(NAMES)
    bio = random.choice(BIOS)
    
    try:
        # 2. Меняем имя и описание
        await client(UpdateProfileRequest(
            first_name=first_name,
            last_name=last_name,
            about=bio
        ))
        print(f"  [+] Имя изменено на: {first_name} {last_name}")
        print(f"  [+] Описание обновлено")
        
        # 3. Ставим аватарку
        if os.path.exists(AVATARS_DIR):
            avatars = [f for f in os.listdir(AVATARS_DIR) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
            if avatars:
                avatar_path = os.path.join(AVATARS_DIR, random.choice(avatars))
                
                # Удаляем старые аватарки (если есть), чтобы не было ошибки лимита
                try:
                    photos = await client.get_profile_photos('me')
                    if photos:
                        await client(DeletePhotosRequest(id=photos))
                except Exception:
                    pass

                # Загружаем новую
                uploaded_photo = await client.upload_file(avatar_path)
                await client(UploadProfilePhotoRequest(file=uploaded_photo))
                print(f"  [+] Аватарка установлена ({os.path.basename(avatar_path)})")
            else:
                print("  [!] В папке avatars нет картинок.")
        else:
            print("  [!] Папка avatars не найдена.")

        await asyncio.sleep(2)
        
    except Exception as e:
        print(f"  [x] Ошибка обновления профиля: {e}")
    finally:
        await client.disconnect()

async def main():
    account_files = glob.glob('account-*.json')
    if not account_files:
        print("Аккаунты не найдены!")
        return
        
    for json_file in account_files:
        await setup_account(json_file)

if __name__ == '__main__':
    asyncio.run(main())