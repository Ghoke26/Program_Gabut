print("===========================================================")
print("Ini adalah tebak-tebak nada sederhana pada musik")
print("===========================================================")
print("")


def mainKembali(data):
    kembali = input("apakah ingin bermain kembali [y/n] : ")
    if kembali.upper() == "Y" :
        data = True
    else :
        data = False
    

loop = True

while loop :
    print("============")
    print("MENU")
    print("============")
    print("1. Main")
    print("2. Exit")
    print("============")
    menu = int(input("pilih no 1-2 :"))
    if menu == 1 :
        print(f"ini adalah menu 1 ")
        mainKembali(loop)
    elif menu == 2 :
        loop = False
    else :
        print("mohon maaf menu tersebut tidak ada, silahkan input ulang !")

print("terima kasihh telah menggunakan ini program saya")
    
