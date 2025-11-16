import random

print("📚 Inglizcha–O‘zbekcha so‘z o‘rganish dasturiga xush kelibsiz!\n")

# So'zlar lug'ati: inglizcha: o'zbekcha
words = {
    "apple": "olma",
    "book": "kitob",
    "sun": "quyosh",
    "water": "suv",
    "house": "uy",
    "school": "maktab",
    "car": "mashina",
    "tree": "daraxt",
    "cat": "mushuk",
    "dog": "it",
    "computer": "kompyuter",
    "phone": "telefon",
    "chair": "stul",
    "table": "stol",
    "window": "deraza",
    "door": "eshik",
    "pen": "ruchka",
    "paper": "qog'oz",
    "bag": "sumka",
    "shoes": "oyoq kiyim",
    "hat": "shapka",
    "milk": "sut",
    "bread": "non",
    "cheese": "pishloq",
    "egg": "tuxum",
    "bird": "qush",
    "flower": "gul",
    "river": "daryo",
    "mountain": "tog‘",
    "city": "shahar",
    "village": "qishloq",
    "friend": "do‘st",
    "family": "oila",
    "food": "ovqat",
    "drink": "ichimlik",
    "schoolbag": "maktab sumkasi",
    "teacher": "o‘qituvchi",
    "student": "talaba",
    "market": "bozor",
    "street": "ko‘cha",
    "road": "yo‘l",
    "train": "poezd",
    "bus": "avtobus",
    "plane": "samolyot",
    "music": "musiqa",
    "song": "qo‘shiq",
    "game": "o‘yin",
    "movie": "kino",
    "story": "hikoya",
    "bookstore": "kitob do‘koni"
}

score = 0
num_questions = 10  # nechta savol beriladi

for i in range(num_questions):
    english_word = random.choice(list(words.keys()))
    correct_answer = words[english_word]
    
    # Variantlar tayyorlash
    options = [correct_answer]
    while len(options) < 4:
        option = random.choice(list(words.values()))
        if option not in options:
            options.append(option)
    
    random.shuffle(options)  # variantlarni aralashtirish
    
    print(f"\nSavol {i+1}: '{english_word}' so'zining to'g'ri tarjimasi qaysi?")
    for idx, option in enumerate(options, 1):
        print(f"{idx}. {option}")
    
    try:
        user_choice = int(input("Tanlang (1-4): "))
        if options[user_choice - 1] == correct_answer:
            print("✔ To'g'ri!")
            score += 1
        else:
            print(f"❌ Noto'g'ri! To'g'ri javob: {correct_answer}")
    except (ValueError, IndexError):
        print(f"❌ Iltimos, 1 dan 4 gacha bo'lgan raqam tanlang! To'g'ri javob: {correct_answer}")

print(f"\nSiz {num_questions} savoldan {score} ta to'g'ri javob berdingiz!")
