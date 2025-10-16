import random
sayi=random.randint(1,100)
print(sayi)
i=0
i+=1
puan=110
while True:
    puan-=10
    tahmin=int(input("Tahmin Yap"))
    if tahmin>sayi:
        print("Sayıyı Küçült")
    elif tahmin<sayi:
        print("sayıyı büyült")
    else :
        print("doğru ")
        print(i,"Denemede Buldunuz")
        print(f"puanınız {puan}")
