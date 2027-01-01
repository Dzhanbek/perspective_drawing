# texts.py

# Списки для случайной подстановки
NAMES = ["Алексей", "Мария", "Дмитрий", "Анна", "Иван", "Елена", "Сергей", "Ольга", "Андрей", "Наталья"]
CITIES_RU = ["Москвы", "Санкт-Петербурга", "Казани", "Новосибирска", "Екатеринбурга", "Краснодара", "Киева", "Минска"]
CITIES_EN = ["London", "New York", "Berlin", "Paris", "Madrid", "Rome", "Toronto", "Sydney"]
CITIES_ES = ["Madrid", "Barcelona", "Ciudad de México", "Buenos Aires", "Bogotá", "Lima", "Santiago"]

MESSAGES_BY_DAY = {
    1: {
        "RU": [
            "Всем привет! Меня зовут {name}, я из {city}. Очень хочу наконец-то разобраться с перспективой!",
            "Привет всем! Вот мой последний рисунок, который я делал до марафона. Как вам?",
            "Здравствуйте! Я совсем новичок, очень боюсь испортить бумагу. Рад быть здесь!",
            "Всем привет! Давно хотел научиться рисовать городские пейзажи. Спасибо, что собрали нас!",
            "Ого, сколько людей! Всем привет из {city}. Буду стараться успевать за всеми.",
            "Я думала, что я одна так мучаюсь с перспективой. Рада, что нас так много!",
            "Привет! Вот моя старая работа. Надеюсь, после марафона будет лучше!",
            "Кто-нибудь уже скачал рабочую тетрадь? Она выглядит очень круто!",
            "Добрый день! Присоединяюсь к вам. Очень жду первого урока."
        ],
        "EN": [
            "Hi everyone! I'm {name} from {city}. I really want to finally understand perspective!",
            "Hello all! Here is my last drawing before the marathon. What do you think?",
            "Hi! I'm a complete beginner, afraid to ruin the paper. Glad to be here!",
            "Hello everyone! Always wanted to learn urban sketching. Thanks for organizing this!",
            "Wow, so many people! Hi from {city}. I'll try to keep up with everyone.",
            "I thought I was the only one struggling with perspective. Glad there are so many of us!",
            "Hi! Here is my old work. Hope it gets better after the marathon!",
            "Has anyone downloaded the workbook yet? It looks so cool!",
            "Good day! Joining you all. Looking forward to the first lesson."
        ],
        "ES": [
            "¡Hola a todos! Soy {name} de {city}. ¡Realmente quiero entender la perspectiva!",
            "¡Hola a todos! Aquí está mi último dibujo antes del maratón. ¿Qué os parece?",
            "¡Hola! Soy un completo principiante, tengo miedo de arruinar el papel. ¡Encantado de estar aquí!",
            "¡Hola a todos! Siempre quise aprender a dibujar paisajes urbanos. ¡Gracias por organizar esto!",
            "¡Guau, cuánta gente! Hola desde {city}. Intentaré seguir el ritmo de todos.",
            "Pensé que era el único que luchaba con la perspectiva. ¡Me alegro de que seamos tantos!",
            "¡Hola! Aquí está mi trabajo anterior. ¡Espero que mejore después del maratón!",
            "¿Alguien ya descargó el libro de trabajo? ¡Se ve genial!",
            "¡Buen día! Me uno a todos ustedes. Esperando la primera lección."
        ]
    },
    2: {
        "RU": [
            "Кто-нибудь уже посмотрел второй урок? У меня голова кругом от этих точек схода, но это так круто!",
            "Пытался нарисовать дом по сетке, как в видео. Вышло кривовато, но я понял принцип!",
            "Спасибо за урок! Я сегодня потратил 2 часа на одну линию горизонта и наконец-то понял, как это работает.",
            "А я использую нитку, как Роберто показывал. Это гениально! Ощущение, будто открыл секретный код.",
            "У кого-нибудь еще не получается ровная перспектива? Или я один такой?",
            "Вот мой прогресс за сегодня. Критика приветствуется!",
            "Второй урок просто огонь! Наконец-то я понял, как работают две точки схода.",
            "Практикуюсь с набросками зданий. Пока выходит не очень, но я не сдаюсь!",
            "Ребята, а вы чувствуете разницу между первым и вторым днем? Мне кажется, я стал лучше видеть пространство."
        ],
        "EN": [
            "Has anyone watched the second lesson yet? My head is spinning from these vanishing points, but it's so cool!",
            "Tried to draw a house using the grid like in the video. Came out a bit crooked, but I got the principle!",
            "Thanks for the lesson! I spent 2 hours on one horizon line today and finally understood how it works.",
            "I'm using a string like Roberto showed. It's genius! Feels like I've unlocked a secret code.",
            "Is anyone else struggling with making the perspective even? Or is it just me?",
            "Here is my progress for today. Criticism is welcome!",
            "The second lesson is just fire! I finally understand how two vanishing points work.",
            "Practicing with building sketches. Not great yet, but I'm not giving up!",
            "Guys, do you feel the difference between day one and two? I think I'm starting to see space better."
        ],
        "ES": [
            "¿Alguien ha visto ya la segunda lección? ¡Me da vueltas la cabeza con estos puntos de fuga, pero es genial!",
            "Intenté dibujar una casa usando la cuadrícula como en el video. ¡Salió un poco torcido, pero entendí el principio!",
            "¡Gracias por la lección! Hoy pasé 2 horas en una línea de horizonte y finalmente entendí cómo funciona.",
            "Estoy usando una cuerda como mostró Roberto. ¡Es genial! Siento que he desbloqueado un código secreto.",
            "¿Alguien más tiene problemas para hacer la perspectiva uniforme? ¿O soy solo yo?",
            "Aquí está mi progreso de hoy. ¡Se aceptan críticas!",
            "¡La segunda lección es fuego! Finalmente entiendo cómo funcionan dos puntos de fuga.",
            "Practicando con bocetos de edificios. Todavía no es genial, pero no me rindo.",
            "Chicos, ¿sienten la diferencia entre el día uno y el dos? Creo que empiezo a ver mejor el espacio."
        ]
    },
    3: {
        "RU": [
            "Ого, сегодня мы добавляем цвет! Я всегда боялся красок, но урок 3 вдохновляет.",
            "Мой рисунок с цветом. Кажется, я переборщил с насыщенностью, но это опыт!",
            "Спасибо за третье видео! Объяснение теней — это просто огонь. Наконец-то я понял, куда падает свет.",
            "Ребята, а кто-нибудь знает, где обещанные 7 советов по перспективе? Или они в последнем уроке?",
            "Я так рад, что решился на этот марафон. Уже вижу прогресс у всех!",
            "Мне кажется, или наши рисунки сегодня стали выглядеть как настоящие иллюстрации? 🔥",
            "Цвет все меняет! Мой пейзаж ожил. Очень доволен результатом.",
            "Кто какие маркеры использует? Я взял акварель, но думаю перейти на спиртовые.",
            "Тени — это самый сложный этап для меня, но благодаря уроку я начал понимать логику."
        ],
        "EN": [
            "Wow, we are adding color today! I've always been afraid of paints, but lesson 3 is inspiring.",
            "My drawing with color. I think I overdid the saturation, but it's an experience!",
            "Thanks for the third video! The explanation of shadows is just fire. I finally understood where the light falls.",
            "Guys, does anyone know where the promised 7 perspective tips are? Or are they in the last lesson?",
            "I'm so glad I decided to do this marathon. I can already see progress in everyone!",
            "Is it just me, or are our drawings starting to look like real illustrations today? 🔥",
            "Color changes everything! My landscape came to life. Very happy with the result.",
            "What markers is everyone using? I went with watercolor but thinking of switching to alcohol markers.",
            "Shadows are the hardest part for me, but thanks to the lesson I'm starting to understand the logic."
        ],
        "ES": [
            "¡Guau, hoy añadimos color! Siempre he tenido miedo a las pinturas, pero la lección 3 es inspiradora.",
            "Mi dibujo con color. Creo que exageré la saturación, ¡pero es una experiencia!",
            "¡Gracias por el tercer video! La explicación de las sombras es fuego. Finalmente entendí dónde cae la luz.",
            "Chicos, ¿alguien sabe dónde están los 7 consejos de perspectiva prometidos? ¿O están en la última lección?",
            "Estoy muy contento de haber decidido hacer este maratón. ¡Ya puedo ver el progreso en todos!",
            "¿Soy yo o nuestros dibujos de hoy empiezan a parecer ilustraciones reales? 🔥",
            "¡El color lo cambia todo! Mi paisaje cobró vida. Muy contento con el resultado.",
            "¿Qué marcadores usa todo el mundo? Usé acuarela pero estoy pensando en cambiar a marcadores de alcohol.",
            "Las sombras son la parte más difícil para mí, pero gracias a la lección empiezo a entender la lógica."
        ]
    },
    4: {
        "RU": [
            "Не могу поверить, что марафон подходит к концу. Сегодняшний урок с тенями — это вишенка на торте!",
            "Вот мой финальный рисунок. Я так горжусь собой! Спасибо Роберто за этот путь.",
            "Ребята, я видел анонс продвинутого курса. Кто-то уже планирует покупать? Я очень хочу продолжить!",
            "Это были лучшие 4 дня. Я узнал больше, чем за целый год самостоятельных попыток.",
            "Огромное спасибо! Я обязательно продолжу рисовать. Всем вдохновения!",
            "Пока все смотрят последний урок, хочу сказать: вы все классные. Давайте не терять связь!",
            "Финальный урок превзошел все ожидания. Свет и тени — это магия.",
            "Уже скучаю по нашим ежедневным челленджам. Надеюсь, будет продолжение.",
            "Кто собирается на продвинутый марафон? Давайте держаться вместе!"
        ],
        "EN": [
            "I can't believe the marathon is coming to an end. Today's lesson on shadows is the cherry on top!",
            "Here is my final drawing. I'm so proud of myself! Thanks Roberto for this journey.",
            "Guys, I saw the announcement for the advanced course. Is anyone already planning to buy? I really want to continue!",
            "These were the best 4 days. I learned more than in a whole year of trying on my own.",
            "Huge thanks! I will definitely keep drawing. Inspiration to everyone!",
            "While everyone is watching the last lesson, I want to say: you are all awesome. Let's not lose touch!",
            "The final lesson exceeded all expectations. Light and shadow is pure magic.",
            "Already missing our daily challenges. Hope there's a continuation.",
            "Who is going to the advanced marathon? Let's stick together!"
        ],
        "ES": [
            "No puedo creer que el maratón esté llegando a su fin. ¡La lección de hoy sobre sombras es la guinda del pastel!",
            "Aquí está mi dibujo final. ¡Estoy muy orgulloso de mí mismo! Gracias Roberto por este viaje.",
            "Chicos, vi el anuncio del curso avanzado. ¿Alguien ya está planeando comprarlo? ¡Realmente quiero continuar!",
            "Estos fueron los mejores 4 días. Aprendí más que en un año entero intentándolo por mi cuenta.",
            "¡Muchas gracias! Definitivamente seguiré dibujando. ¡Inspiración para todos!",
            "Mientras todos ven la última lección, quiero decir: todos son geniales. ¡No perdamos el contacto!",
            "La lección final superó todas las expectativas. La luz y la sombra son pura magia.",
            "Ya extraño nuestros desafíos diarios. Espero que haya una continuación.",
            "¿Quién va al maratón avanzado? ¡Mantengámonos juntos!"
        ]
    }
}