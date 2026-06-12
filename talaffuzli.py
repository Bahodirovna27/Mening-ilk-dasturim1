from tkinter import *
import random
from gtts import gTTS
import pygame
from io import BytesIO

# Ovoz tizimini ishga tushiramiz
pygame.mixer.init()

w = Tk()
w.title("Lug'at")
w.geometry("400x400")



 #   "xavotirlangan, tashvishlangan": "anxious", "juda yomon": "awful",
#    "iborat boʻlmoq": "consist", "xohlamoq, istamoq": "desire",
#    "chanqoq, sabrsiz": "eager", "oila a'zolar": "household",
 #   "niyat, maqsad": "intent", "landshaft, manzara": "landscape",
#    "ko'tarmoq": "lift", "yuklamoq": "load", "oʻpka": "lung",
#    "ishora, harakat": "motion", "temp, sur'at": "pace",
#    "odobli, aql-xushli": "polite", "egalik qilmoq, bor boʻlmoq": "possess",
#    "juda tez": "rapidly", "ta'kidlamoq": "remark",
#    "qidirmoq, izlamoq": "seek", "nur taratmoq/sochmoq": "shine",
''' "to'kmoq, to'kib yubormoq": "spill", "olib kelmoq": "bring",
    "qal’a, saroy": "castle", "buyruq bermoq": "command",
    "maslahat bermoq": "counsel", "ta’minlamoq, kafolatlamoq": "ensure",
    "portlash": "explosion", "taqinchoqlar": "jewelry",
    "qo‘nmoq": "land", "meteor": "meteor", "maxluq": "monster",
    "shimoliy": "northern", "olis, uzoq": "remote",
    "janubiy": "southern", "haykal": "statue", "bug‘": "steam",
    "bo‘ysunmoq": "submit", "ibodatxona": "temple",
    "yuqori qism": "upper", "begona o‘t": "weed", "qanot": "wing",'''
lugat = {    
    "o`q": "arrow",
    "jang, urush": "battle",
    "kamon": "bow",
    "qo'rqmas, jasur": "brave",
    "boshliq, sardor": "chief",
    "kamchilik, salbiy jihat": "disadvantage",
    "dushman, g'anim": "enemy",
    "kirish yo'li": "entrance",
    "arang, zo'rg'a": "hardly",
    "niyat qilmoq": "intend",
    "kulgi, shodlik": "laughter",
    "g'o'la": "log",
    "armiya, harbiy": "military",
    "bo'ysunmoq, itoat etmoq": "obey",
    "olmoq, qo'lga kiritmoq": "secure",
    "barqaror, muttasil": "steady",
    "ishonmoq": "trust",
    "aylantirib bog'lamoq": "twist",
    "magan taqdirda": "unless",
    "qurol-yarog'": "weapon",
    "bag'r, ko'ks": "chest",
    "ishonch, dadillik": "confidence",
    "natija, oqibat": "consequence",
    "falokat, halokat": "disaster",
    "tashvishga solmoq": "disturb",
    "tahminan hisoblamoq": "estimate",
    "sharaflamoq, hurmat qilmoq": "honor",
    "lol qoldirmoq": "impress",
    "marafon": "marathon",
    "tor": "narrow",
    "xira": "pale",
    "g'adir-budur, dag'al": "rough",
    "qoniqtirmoq, mamnun qilmoq": "satisfy",
    "baqirmoq, qichqirmoq": "scream",
    "sezuvchan, ta'sirchan": "sensitive",
    "soya": "shade",
    "to'ldirmoq, qo'shmoq": "supplement",
    "dahshat, qo'rquv": "terror",
    "xatar, xavf": "threat",
    "qurbon": "victim"

}

current_key = random.choice(list(lugat.keys()))

label = Label(w, text=current_key, font=("Arial", 16, "bold"), pady=10)
label.pack()

def yangi_soz():
    global current_key
    current_key = random.choice(list(lugat.keys()))
    label.config(text=current_key)
    label2.config(text="")

label2 = Label(w, text="", font=("Arial", 18, "italic"), fg="green", pady=10)
label2.pack()

def javob():
    ingliz = lugat[current_key]
    label2.config(text=ingliz)

# 🔊 Pydroid uchun xavfsiz talaffuz funksiyasi
def talaffuz_qil():
    ingliz_soz = lugat[current_key]
    
    # Faylni xotiraga yozmasdan to'g'ridan-to'g'ri operativ xotirada (RAM) saqlaymiz
    tts = gTTS(text=ingliz_soz, lang='en')
    fp = BytesIO()
    tts.write_to_fp(fp)
    fp.seek(0)
    
    # Yuklangan audioni eshittiramiz
    pygame.mixer.music.load(fp)
    pygame.mixer.music.play()

button = Button(w, text="Yangi soʻz", bg="skyblue", font=("Arial", 12), width=15, command=yangi_soz)
button.pack(pady=5)

button2 = Button(w, text="In English", bg="red", font=("Arial", 12), width=15, command=javob)
button2.pack(pady=5)

button3 = Button(w, text=" Talaffuz", bg="pink", font=("Arial", 12), fg="blue", width=15, command=talaffuz_qil)
button3.pack(pady=5)

w.mainloop()
