# son = float(input("Juft son kiriting: "))
# if son%2==0:
#     print("Rahmat!")
# else:
#     print("Bu son juft emas.")

# yosh = int(input("Yoshingiz nechida?"))

# if yosh <= 4 or yosh >= 60:
#     narh = 0
# elif yosh < 18:
#     narh = 10000
# else:
#     narh = 20000


# print(f"Chipta {narh} so'm")


# x = float(input("Birinchi sonni kiriting: "))
# y = float(input("Ikkinchi sonni kiriting: "))
# if x == y:
#     print(f"{x}={y}")
# elif x < y:
#     print(f"{x}<{y}")
# else:
#     print(f"{x}>{y}")


# mahsulotlar = [
#     "un",
#     "yog'",
#     "sovun",
#     "tuxum",
#     "piyoz",
#     "kartoshka",
#     "olma",
#     "banan",
#     "uzum",
#     "qovun",
# ]

# savat = []

# for n in range(5):
#     savat.append(input(f"Savatga {n + 1}-mahsulotni qo'shing: "))

# if savat:
#     for mahsulot in savat:
#         if mahsulot in mahsulotlar:
#             print(f"Do'konimizda {mahsulot} bor")
#         else:
#             print(f"Do'konimizda {mahsulot} yo'q")
# else:
#     print("Savatingiz bo'sh")


# mahsulotlar = [
#     "un",
#     "yog'",
#     "sovun",
#     "tuxum",
#     "piyoz",
#     "kartoshka",
#     "olma",
#     "banan",
#     "uzum",
#     "qovun",
# ]


# savat = []
# for n in range(5):
#     savat.append(input(f"Savatga {n + 1}-mahsulotni qo'shing: "))

# bor_mahsulotlar = []
# mavjud_emas = []
# for mahsulot in savat:
#     if mahsulot in mahsulotlar:
#         bor_mahsulotlar.append(mahsulot)
#     else:
#         mavjud_emas.append(mahsulot)

# if mavjud_emas:
#     print("Do'konimizda quyidagi mahsulotlar yo'q:")
# for mahsulot in mavjud_emas:
#     print(mahsulot)

# print("Siz so'ragan barcha mahsulotlar do'konimizda bor")
# for mahsulot in bor_mahsulotlar:
#     print(mahsulot)

# users = ["alisher1983", "aziza", "yasina", "umar"]

# login = input("Yangi login tanlang:")

# if login in users:
#     print("Login band, yangi login tanalng!")
# else:
#     print("Xush kelibsiz!")


# fruits_color = {
#     "olma": "qizil",
#     "banan": "sariq",
#     "shaftoli": "sariq",
#     "o'rik": "sariq",
#     "tarvuz": "qizil",
# }

# for fruit, color in sorted(fruits_color.items()):
#     print(f"{fruit.title()}ning rangi {color}.")

# countries = {
#     "uzbekistan": "toshkent",
#     "qozog'iston": "astana",
#     "rossiya": "moskva",
#     "aqsh": "vashington",
#     "qirg'iziston": "bishkek",
#     "tojikiston": "dushanbe",
#     "turkmaniston": "ashxobod",
#     "turkiya": "anqara",
#     "xitoy": "pekin",
#     "yaponiya": "tokio",
#     "germaniya": "berlin",
#     "fransiya": "parij",
# }
# print("Dunyo davlatlari ro'yxati:")
# for country in sorted(countries):
#     print(country.title().upper())

# print("\nDavlatlar poytaxtlari ro'yxati:")
# for citiy in sorted(countries.values()):
#     print(citiy.title())

# menyu = {
#     "osh": 35000,
#     "lag'mon": 30000,
#     "manti": 28000,
#     "somsa": 8000,
#     "shashlik": 18000,
#     "sho'rva": 32000,
#     "norin": 30000,
#     "chuchvara": 26000,
#     "mastava": 25000,
#     "dimlama": 34000,
# }

# mijoz = ["osh", "chuchvara shorva", "mastava"]
# for taom in mijoz:
#     if taom in menyu:
#         print(f"{taom.title()} {menyu[taom]} so'm")
#     else:
#         print(f"Kechirasiz, bizda {taom} yo'q")


# mashina1 = {"model": "Nexia", "rangi": "oq"}
# mashina2 = {"model": "Cobalt", "rangi": "qora"}
# mashina3 = {"model": "Malibu", "rangi": "oq"}


# cars = [mashina1, mashina2, mashina3]

# print(cars[0]["model"])


imom_buxoriy = {
    "ismi": "Imom Buxoriy",
    "tugilgan_yili": 810,
    "vafot_etgan_yili": 870,
    "tugilgan_joyi": "Buxoro",
    "mashhur_asari": [
        "Sahih al-Buxoriy",
        "Al-Adab al-Mufrad",
        "At-Tarix al-Kabir",
    ],
}

imom_muslim = {
    "ismi": "Imom Muslim",
    "tugilgan_yili": 821,
    "vafot_etgan_yili": 875,
    "tugilgan_joyi": "Nishopur",
    "mashhur_asari": [
        "Sahih Muslim",
        "Al-Kuna va-l-Asmo",
        "At-Tamyiz",
    ],
}

imom_termiziy = {
    "ismi": "Imom Termiziy",
    "tugilgan_yili": 824,
    "vafot_etgan_yili": 892,
    "tugilgan_joyi": "Termiz",
    "mashhur_asari": [
        "Sunan at-Termiziy",
        "Ash-Shamoil an-Nabaviyya",
        "Al-Ilal al-Kabir",
    ],
}

imom_abu_dovud = {
    "ismi": "Imom Abu Dovud",
    "tugilgan_yili": 817,
    "vafot_etgan_yili": 889,
    "tugilgan_joyi": "Sijiston",
    "mashhur_asari": [
        "Sunan Abu Dovud",
        "Al-Marasil",
        "Kitob az-Zuhd",
    ],
}


muhddislar = [imom_buxoriy, imom_muslim, imom_termiziy, imom_abu_dovud]

for muhddis in muhddislar:
    asarlar = muhddis["mashhur_asari"]
    print(
        f"\n{muhddis['ismi']} {muhddis['tugilgan_yili']}-yilda {muhddis['tugilgan_joyi']}da tavallud topgan va {muhddis['vafot_etgan_yili']}-yilda vafot etgan."
    )
    for asar in muhddis["mashhur_asari"]:
        print(asar)
