print("Mars IT'ga Hush Kelibsiz!")

parol_1=1235
username_1="Yoki"

def login():
    while True:
        parol=int(input("Parol kiriting: "))
        username=input("Username kiriting: ")
        if parol_1==parol and username_1==username:
            print("✅ Assalomu alaykum siz tizimga kirdingiz 🤙")
            break
        else:
            print("❌ Parol yoki username xato")
            print("Qayta urinib ko'ring 😎")
login()
