import firebase_admin
from firebase_admin import credentials, firestore

if not firebase_admin._apps:
    cred = credentials.Certificate('serviceAccountKey.json')
    firebase_admin.initialize_app(cred)
db = firestore.client()

def clear_links():
    print("Очищаем ссылки в Firebase...")
    doc_ref = db.collection('marathon_links').document('current')
    
    # Устанавливаем пустые значения
    doc_ref.set({
        'RU': "",
        'EN': "",
        'ES': ""
    })
    print("Ссылки удалены. Боты временно не будут выдавать кнопки.")

if __name__ == '__main__':
    clear_links()