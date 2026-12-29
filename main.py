import os
from dotenv import load_dotenv
from google import genai
from sikayetler import SIKAYETLER

def qerar_ver(sikayet):
    metn = sikayet["metn"]
    if metn == "":
        return "BOŞ"
    metn = metn.replace("I", "ı").lower()
    if sikayet["vip"] or ("pul qaytarma" in metn and sikayet["mebleg"] >= 100):
        return "MENECER"
    elif "zədəli" in metn or "sınıq" in metn:
        return "OPERATOR"
    else:
        return "AVTO"


saylar = {"MENECER": 0, "OPERATOR": 0, "AVTO": 0}  # dictionary: hər qərardan neçə dənə
musteriler = set()                                  # set: təkrarsız müştəri adları
neticeler = []                                      # list: bütün nəticələr

for sikayet in SIKAYETLER:
    qerar = qerar_ver(sikayet)

    if qerar == "BOŞ":
        continue  # bu şikayəti saymırıq, növbətiyə keçirik

    saylar[qerar] += 1
    musteriler.add(sikayet["ad"])
    neticeler.append((sikayet["id"], qerar))  # tuple: (nömrə, qərar)

for nomre, qerar in neticeler:
    print(nomre, "->", qerar)

print(saylar)
print("Fərqli müştəri sayı:", len(musteriler))

load_dotenv()  # .env faylını oxuyur
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = "gemini-3.5-flash"

mesajlar = ""

for sikayet in SIKAYETLER:
    if qerar_ver(sikayet) == "AVTO":
        mesajlar += f"{sikayet['id']}: {sikayet['metn']}\n"

print(mesajlar)


telimat = """
Rol: Sən onlayn mağazanın müştəri şikayətlərini təhlil edən təcrübəli mütəxəssissən.
Tapşırıq: hansı müştərilərin qəzəbli olduğunu tap. Qəzəbli müştəri belə müştəridir: narazılığını sərt, kinayəli və ya hövsələsiz tonda bildirir, mağazanı ittiham edir, yaxud bir daha alış-veriş etməyəcəyini deyir. Söyüş və ya açar söz olmaya bilər, mənaya və tona bax. Sadəcə sual verən və ya problemi sakit yazan müştəri qəzəbli deyil.
Format: yalnız şikayətlərin nömrələrini yaz, kiçikdən böyüyə, vergüllə. Başqa heç nə yazma. Nümunə: 2, 5, 11
"""

cavab = client.models.generate_content(
    model=MODEL,
    contents=telimat + "\nMesajlar:\n" + mesajlar,
)

print("Qəzəbli müştərilər:", cavab.text)