import asyncio
from datetime import datetime, timedelta
from telethon import TelegramClient
from telethon.tl.types import Channel, Chat
from telethon.tl.functions.channels import DeleteChannelRequest

# --- Настройки ---
API_ID = int(__import__("os").environ["TELEGRAM_API_ID"])
API_HASH = __import__("os").environ["TELEGRAM_API_HASH"]
SESSION_NAME = 'technical_session' # Сессия создателя (Antony)

# Сколько дней хранить чат (5 дней = 5)
DAYS_TO_KEEP = 5

async def cleanup_old_chats():
    print("Запуск очистки старых чатов...")
    
    client = TelegramClient(SESSION_NAME, API_ID, API_HASH)
    await client.start()
    
    # Получаем текущую дату
    from datetime import timezone
    now = datetime.now(timezone.utc)
    threshold_date = now - timedelta(days=DAYS_TO_KEEP)
    print(f"Удаляем чаты, созданные раньше: {threshold_date.strftime('%Y-%m-%d %H:%M')}")

    deleted_count = 0
    
    # Проходим по всем диалогам (чатам и каналам)
    async for dialog in client.iter_dialogs():
        entity = dialog.entity
        
        # Нас интересуют только группы (megagroups)
        if isinstance(entity, Channel) and entity.megagroup:
            # Проверяем, что мы создатель/админ этого чата
            if entity.creator or entity.admin_rights:
                # Получаем дату создания чата
                created_at = entity.date
                
                # Проверяем название (чтобы случайно не удалить личные важные чаты)
                title = entity.title
                if "Марафон" in title or "Marathon" in title or "Maratón" in title:
                    
                    if created_at < threshold_date:
                        print(f"\n[!] Найден старый чат: '{title}' (Создан: {created_at.strftime('%Y-%m-%d')})")
                        try:
                            await client(DeleteChannelRequest(channel=entity))
                            print(f"  [+] Чат успешно удален.")
                            deleted_count += 1
                            await asyncio.sleep(2) # Пауза, чтобы не получить FloodWait
                        except Exception as e:
                            print(f"  [x] Ошибка при удалении: {e}")
                    else:
                        print(f"  [i] Чат '{title}' еще молодой (Создан: {created_at.strftime('%Y-%m-%d')}), оставляем.")

    await client.disconnect()
    print(f"\nОчистка завершена. Удалено чатов: {deleted_count}")

if __name__ == '__main__':
    asyncio.run(cleanup_old_chats())