    # with open("products.txt", "w", encoding="utf-8") as f:
    #     for i in range(1, 6):
    #         nom = input(f"{i}-mahsulot nomini kiriting: ")
    #         f.write(nom + "\n")
    #
    # print("Mahsulotlar:")
    # with open("products.txt", "r", encoding="utf-8") as f:
    #     print(f.read())
#---------------------**********************************************-----------
    # with open("contacts.txt", "a", encoding="utf-8") as f:
    #     while True:
    #         ism = input("Ism (tugatish uchun stop): ")
    #         if ism.lower() == "stop":
    #             break
    #
    #         raqam = input("Telefon raqami: ")
    #         if raqam.lower() == "stop":
    #             break
    #
    #         f.write(f"{ism}: {raqam}\n")
#-----------------------*******************************--------------------
    # while True:
    #     matn = input("Matn kiriting (tugatish uchun stop): ")
    #     if matn.lower() == "stop":
    #         break
    #
    #     with open("notes.txt", "a", encoding="utf-8") as f:
    #         f.write(matn + "\n")
#------------------------************************------------------------------
    # mahsulotlar = {}
    #
    # with open("new_products.txt", "r", encoding="utf-8") as f:
    #     for qator in f:
    #         if qator.strip():
    #             nom, narx = qator.rsplit(maxsplit=1)
    #             mahsulotlar[nom] = int(narx)
    #
    # qimmat = max(mahsulotlar, key=mahsulotlar.get)
    # arzon = min(mahsulotlar, key=mahsulotlar.get)
    #
    # print("Jami narx:", sum(mahsulotlar.values()))
    # print("Eng qimmat:", qimmat, mahsulotlar[qimmat])
    # print("Eng arzon:", arzon, mahsulotlar[arzon])
#---------------------------***************************************----------------
    # with open("names.txt", "r", encoding="utf-8") as f:
    #     ismlar = f.read().splitlines()
    #
    # with open("long_names.txt", "w", encoding="utf-8") as uzun, \
    #      open("short_names.txt", "w", encoding="utf-8") as qisqa:
    #     for ism in ismlar:
    #         ism = ism.strip()
    #         if not ism:
    #             continue
    #         if len(ism) > 5:
    #             uzun.write(ism + "\n")
    #         else:
    #             qisqa.write(ism + "\n")
#-------------------*********************************-------------------------------
    # try:
    #     with open("text.txt", "r", encoding="utf-8") as f:
    #         matn = f.read()
    #
    #     with open("copy.txt", "w", encoding="utf-8") as f:
    #         f.write(matn)
    #
    #     print("Nusxa olindi")
    # except FileNotFoundError:
    #     print("text.txt fayli topilmadi")
#--------------------------****************************************---------------
    # soz = input("So'z kiriting: ").lower()
    #
    # try:
    #     with open("new_text.txt", "r", encoding="utf-8") as f:
    #         sozlar = f.read().lower().split()
    #
    #     soni = 0
    #     for s in sozlar:
    #         if s.strip(".,!?:;\"()") == soz:
    #             soni += 1
    #
    #     if soni > 0:
    #         print(f"So'z {soni} marta qatnashgan")
    #     else:
    #         print("So'z topilmadi")
    # except FileNotFoundError:
    #     print("new_text.txt fayli topilmadi")
#-------------------------****************************-----------------------------
    # talabalar = {}
    #
    # with open("students.txt", "r", encoding="utf-8") as f:
    #     for qator in f:
    #         if qator.strip():
    #             ism, ball = qator.rsplit(maxsplit=1)
    #             talabalar[ism] = int(ball)
    #
    # eng_yaxshi = max(talabalar, key=talabalar.get)
    # ortacha = sum(talabalar.values()) / len(talabalar)
    #
    # print("Eng yuqori ball:", eng_yaxshi, talabalar[eng_yaxshi])
    # print("O'rtacha ball:", ortacha)
    #
    # with open("passed.txt", "w", encoding="utf-8") as otgan, \
    #      open("failed.txt", "w", encoding="utf-8") as otmagan:
    #     for ism, ball in talabalar.items():
    #         if ball >= 70:
    #             otgan.write(f"{ism} {ball}\n")
    #         else:
    #             otmagan.write(f"{ism} {ball}\n")
#------------------------*****************---------------------------------------
    # try:
    #     with open("bek.txt", "rb") as f:
    #         malumot = f.read()
    #
    #     bayt = len(malumot)
    #     print(f"Hajmi: {bayt} bayt")
    #     print(f"Hajmi: {bayt / 1024:.2f} KB")
    # except FileNotFoundError:
    #     print("bek.txt fayli topilmadi")
#-------------------*******************************---------------------------------
import os
import shutil

os.chdir(os.path.dirname(os.path.abspath(__file__)))
os.makedirs("backup", exist_ok=True)

try:
    for i in range(1, 21):
        shutil.copy("images/img.png", f"backup/image_{i}.png")
    print("20 ta nusxa yaratildi")
except FileNotFoundError:
    print("images/img.png topilmadi")