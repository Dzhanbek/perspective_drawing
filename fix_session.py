from telethon import TelegramClient

# Данные из твоего account-1.json
API_ID = int(__import__("os").environ["TELEGRAM_API_ID"])
API_HASH = __import__("os").environ["TELEGRAM_API_HASH"]
SESSION_NAME = 'account-1'

async def main():
    print("Запуск авторизации...")
    print("Введи номер телефона своего аккаунта (в формате +123456789):")
    
    # Создаем клиент
    client = TelegramClient(SESSION_NAME, API_ID, API_HASH)
    await client.start() # <--- Здесь Telethon попросит номер и код
    
    me = await client.get_me()
    print(f"Успешно авторизован как: {me.first_name} (@{me.username})")
    await client.disconnect()

if __name__ == '__main__':
    import asyncio
    asyncio.run(main())