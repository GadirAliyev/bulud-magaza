# Bayraq yoxlayıcı. İşə sal, komandanın adını və bayraqları yaz.
import hashlib

CAVABLAR = {
    1: "f6fdfb6592683f42ea69003636875998904d9b5c21ff4af06de56a887f30dfb8",
    2: "d4f55dbfb0de9ab3c5930d102e3f3beee7ed933443d67be69dc9ca277af18a60",
    3: "724423bb15de9bb50f60ae2f8c6ab4557a6f2f5f1afbaadfaf3b9dd73a51949a",
    4: "a0dedabebe23c54603d86824cba0efbfca893f9f18e006d391f8416ef6bfbae0",
    5: "8584f7291ef300e1dd91aacea9aa9dd4e8242238214ec2375a815c7655c1182c",
}

def duzdur(nomre, bayraq):
    temiz = bayraq.strip().upper().replace(" ", "")
    temiz = temiz.replace("FLAG{", "").replace("}", "")
    kod = hashlib.sha256(("bulud" + str(nomre) + temiz).encode()).hexdigest()
    return kod == CAVABLAR[nomre]

komanda = input("Komandanın adı: ")
tapilan = 0

for nomre in CAVABLAR:
    while True:
        bayraq = input(f"{nomre}-ci bayraq (çıxmaq üçün Enter): ")
        if bayraq.strip() == "":
            break
        if duzdur(nomre, bayraq):
            print("Düzdür!")
            tapilan += 1
            break
        print("Hələ yox. Bir də yoxla.")
    if bayraq.strip() == "":
        break

print(f"Tapılan bayraqlar: {tapilan}/{len(CAVABLAR)}")

if tapilan == len(CAVABLAR):
    with open("NETICE.md", "w", encoding="utf-8") as fayl:
        fayl.write(f"# {komanda}\n\nBuludMağaza missiyası tamamlandı: 5/5 bayraq.\n")
    print("Təbriklər! NETICE.md faylı yarandı. Onu GitHub-a yüklə.")
