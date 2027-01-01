import firebase_admin
from firebase_admin import credentials, db
from datetime import datetime
import time

DB_URL = 'https://perspective-marathones-default-rtdb.europe-west1.firebasedatabase.app'
CRED_FILE = 'serviceAccountKey.json'

if not firebase_admin._apps:
    cred = credentials.Certificate(CRED_FILE)
    firebase_admin.initialize_app(cred, {'databaseURL': DB_URL})

def create_room():
    today_str = datetime.now().strftime("%Y_%m_%d")
    room_id = f"room_{today_str}"
    
    # Записываем комнату в базу данных, чтобы start.html её нашел
    ref = db.reference('rooms')
    ref.child(room_id).set({
        'created_at': int(time.time() * 1000),
        'title': f'Марафон {datetime.now().strftime("%d.%m")}'
    })
    
    print(f"[+] Создана комната: {room_id}")
    print(f"[+] Ссылка для входа: https://vitruviy.com/start.html (или file://.../start.html для теста)")
    print(f"[+] Прямая ссылка на чат: index.html?room={room_id}")

if __name__ == '__main__':
    create_room()