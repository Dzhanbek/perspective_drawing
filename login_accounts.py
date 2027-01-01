import json
import glob
import os
import socks
from telethon import TelegramClient

def login_all():
    # Ищем все JSON файлы аккаунтов
    account_files = glob.glob('account-*.json')
    
    if not account_files:
        print("Файлы account-*.json не найдены в текущей папке!")
        return

    for json_file in account_files:
        base_name = json_file.replace('.json', '')
        session_file = f"{base_name}_telethon" # Создадим новую сессию
        
        print(f"\n--- Авторизация аккаунта: {json_file} ---")
        
        with open(json_file, 'r', encoding='utf-8') as f:
            config = json.load(f)
        
        api_id = config.get('app_id')
        api_hash = config.get('app_hash')
        
        # Настройка прокси (если он есть в JSON)
        proxy_config = None
        p = config.get('proxy')
        if p:
            proxy_config = (socks.SOCKS5, p['addr'], p['port'], True, p.get('username'), p.get('password'))
            print(f"Используем прокси: {p['addr']}")

        client = TelegramClient(session_file, api_id, api_hash, proxy=proxy_config)
        
        try:
            client.start() # Здесь Telethon попросит номер и код
            print(f"Успешно! Сессия сохранена в файл {session_file}.session")
            
            # Записываем имя файла сессии прямо в JSON
            config['session_file'] = f"{session_file}.session"
            with open(json_file, 'w', encoding='utf-8') as f:
                json.dump(config, f, ensure_ascii=False, indent=4)
                
        except Exception as e:
            print(f"Ошибка авторизации: {e}")
        finally:
            client.disconnect()

if __name__ == '__main__':
    login_all()