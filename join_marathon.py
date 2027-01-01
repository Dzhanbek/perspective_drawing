import asyncio
import json
import glob
import os
import random
from telethon import TelegramClient
from telethon.tl.functions.messages import ImportChatInviteRequest
from telethon.errors import UserAlreadyParticipantError
import firebase_admin
from firebase_admin import credentials, firestore

# --- Настройки Firebase ---
if not firebase_admin._apps:
    cred = credentials.Certificate('serviceAccountKey.json')
    firebase_admin.initialize_app(cred)
db = firestore.client()

# --- Приветствия (взяты из реального чата PDF) ---
GREETINGS_EN = [
    "Hi I'm {name} from Ireland. Looking forward to this",
    "Hello all! I'm {name}. Nice to meet you all!",
    "Hi! I'm {name} from Luxembourg. I have always had problems with perspective so I look forward to the lessons!",
    "Hi i am {name} and I like painting landscapes and the perspective is always problem with me... Iam from the Czech Republic",
    "Hello everybody! I'm {name} from Switzerland. I love drawing, but perspective is not my best friend !!",
    "{name} from Portugal. I also struggle with perspective!",
    "Hi, I'm {name} from Sweden. Looking forward to learn about perspective.",
    "{name} from Seattle! Hoping for tips and tricks for establishing perspective in my urban sketching",
    "Hi everyone! I'm {name}, joining from Barcelona! I've just started my drawing journey",
    "Hey! I'm {name}, from Portugal. Excited to learn and follow new tips. Nice to meet you all",
    "Hi! I'm {name}, currently living in Bahrain, looking forward to learning more",
    "Hi everybody..I am {name} from Warsaw, Poland. I started painting watercolour and acrylics 2 years ago. I like painting architecture",
    "Hi everyone. I am {name} from Romania. I'm a novice and looking forward to this course",
    "Hi, I'm {name} from South Wales UK. and I'm a watercolourist. To me, perspective is a sore point",
    "Hi, I'm {name} from Switzerland. I'd love to learn more about perspective in this workout",
    "Hello everyone. I am {name} from Serbia. Am second year student of artschool looking forward to drawing with everyone!!",
    "Hi everyone! I'm {name} from Portugal. I'm completely new to perspective drawing, but I'm here today to learn the fundamentals",
    "Hi I'm new to this too I'm in the UK using art as post stroke cognitive therapy",
    "Hi, I'm {name} from Italy. I like painting with watercolors.",
    "Hello all. My name is {name}, and from New Orleans. Took up watercolor three years ago at the age of 67",
    "Hi. I am {name}. A Basque living in Oxford and loving sketching and watercolours",
    "Hello, everyone. {name}, from California. Started watercolor about a year ago",
    "Hi all. I am {name} from Suffolk Uk. Started my art journey around three years ago at the age of 69",
    "Good morning (where I am, LOL) I'm {name}, from the mountains of Colorado, US",
    "Halo, greetings from the Czech Republik.",
    "Hi, from Madrid, Spain! Perspective makes me crazy!",
    "Hello from Florida, U.S.",
    "Hello. I'm {name}, and I'm really looking forward to the course. Thank you!",
    "Hi, I'm {name} from Ukraine. Painting is my hobby",
    "Hello, I'm originally from Ukraine but living in New York for many years",
    "Hi from Germany. I'm just a beginner and have no idea about perspective",
    "Hi y'all! My name is {name}, I live in the Netherlands, and I'd love to learn more about perspective",
    "Hi everyone! I'm {name} from Estonia. Started painting about three years ago",
    "Hello! I'm {name} from Romania. I really love drawing and painting but I feel I have no structure",
    "Hi all, I'm {name} from Warsaw, Poland. I've started watercolor painting this August",
    "Hi . I m from Malta. I took some Art classes but still a long way to go",
    "Hello , I am {name} from NC, USA , I have trouble with 3 point perspectives",
    "Hi everyone! I am {name} from New Jersey, USA. I'm an architect by profession",
    "Hi, I'm a 1 from Northumberland in the uk.",
    "Hi. I have always struggled with perspective and I think I have a bit of a block about it",
    "I very often struggle with perspective. These lessons will certainly help me get a better handle on it",
    "I paint interior sceens and cityscape would love to reach a higher level with perspective!",
    "Hi, I'm {name} from Mykonos, Greece. It's difficult for me to draw with prospective",
    "Hello to all I am {name} from Croatia",
    "Hi, I'm {name}, a German living in California. I enjoy Urban Sketching",
    "Hi , I'm from Jordan. This are some of my work. Thanks for this opportunity",
    "Hi, I live in Serbia. I want to draw big urban landscapes, but for now I struggle with little sketches",
    "Hello! My name is {name} and I look forward to re-learning perspective!",
    "Hi, I'm from Scotland, started attending an art class last year",
    "Hello everyone! This is {name} from Hellas (Grrece).",
    "Hi, I'm excited to learn perspective. Looking forward to learning-I'm from Hawaii",
    "Hi, Joining from Stockholm Sweden.",
    "Hello Rob, thank you for the upcoming event. Is it live sessions or pre-recorded videos?",
    "Hi I am {name}. I need to understand perspective to make drawings look right to the eye.",
    "Hello everyone! I'm from Bulgaria. Have a wonderful day",
    "Hi, looking forward to this very much.. {name} U.K",
    "Ernesto here from Salamanca, España. Looking forward to this class on perspective!",
    "Hello from California central coast. I'm {name} and am looking forward to this class!",
    "Hi {name} here, I joined to learn about the concept of perspective in drawing",
    "Hi, I'm {name} from Athens Greece. Happy for the course",
    "I'm {name} from Kalamata..",
    "Hi, i am from the Netherlands.",
    "Joining from Ireland.",
    "Hi, I'm Georgian living in US, painter, do landscapes a lot, always struggled with perspective",
    "I'm from Northeast Tennessee in the USA. I am a watercolor artist and perspective has always been my nemesis",
    "This was such a challenge to fo. Ready to learn",
    "Good morning from the Netherlands.",
    "Good afternoon, I would like to take this opportunity to thank Dzhambek and his team very much for this chance to draw in perspective",
    "Thank you for the opportunity, Dzhambek! Looking forward to the next lesson",
    "Good morning Dzhambek, I know I am a bit late, but finall, I managed to finish"
]

def get_links_from_firebase():
    print("[Firebase] Получаем актуальные ссылки...")
    doc = db.collection('marathon_links').document('current').get()
    if doc.exists:
        return doc.to_dict()
    return None

async def process_account(json_file, links):
    print(f"\n[Аккаунт] Запуск {json_file}...")
    
    with open(json_file, 'r', encoding='utf-8') as f:
        config = json.load(f)
    
    api_id = config.get('app_id')
    api_hash = config.get('app_hash')
    session_name = json_file.replace('.json', '')
    
    if not os.path.exists(f"{session_name}.session"):
        print(f"  [!] Не найден файл {session_name}.session! Пропускаем.")
        return

    client = TelegramClient(session_name, api_id, api_hash)
    
    try:
        await client.connect()
        if not await client.is_user_authorized():
            print("  [!] Сессия не авторизована. Пропускаем.")
            await client.disconnect()
            return

        # Получаем имя аккаунта
        me = await client.get_me()
        my_name = me.first_name or "Friend"

        # Берем ссылку
        link = links.get('RU') or links.get('EN')
        if not link:
            print("  [!] Нет ссылки в Firebase.")
            await client.disconnect()
            return

        # Вступаем
        invite_hash = link.split('+')[-1] if '+' in link else link.split('/')[-1]
        
        try:
            await client(ImportChatInviteRequest(invite_hash))
            print(f"  [+] Успешно вступил в чат")
        except UserAlreadyParticipantError:
            print(f"  [=] Уже состоит в чате")
        except Exception as e:
            print(f"  [x] Ошибка вступления: {e}")
            await client.disconnect()
            return
            
        await asyncio.sleep(2) # Пауза после вступления

        # Отправляем приветствие
        try:
            entity = await client.get_entity(link)
            
            # Берем случайное английское приветствие и подставляем имя
            text = random.choice(GREETINGS_EN).format(name=my_name)
                
            await client.send_message(entity, text)
            print(f"  [+] Отправлено приветствие: {text[:50]}...")
            
        except Exception as e:
            print(f"  [x] Ошибка при отправке: {e}")

    except Exception as e:
        print(f"  [x] Критическая ошибка: {e}")
    finally:
        await client.disconnect()

async def main():
    links = get_links_from_firebase()
    if not links:
        print("Ссылки не найдены в Firebase.")
        return

    account_files = glob.glob('account-*.json')
    
    for json_file in account_files:
        await process_account(json_file, links)
        await asyncio.sleep(5) # Пауза между аккаунтами

if __name__ == '__main__':
    asyncio.run(main())