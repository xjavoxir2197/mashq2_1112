# 1 - misol
ball = int(input("Imtihon ballingizni kiriting (0-100): "))

if ball > 90:
    print("A’lo!")
elif 75 <= ball <= 89:
    print("Yaxshi!")
elif 50 <= ball <= 74:
    print("Qoniqarli")
else: # ball < 50
    print("Yiqildingiz!")

# 2 - misol
summa = int(input("Xarid summasini kiriting (so‘mda): "))

if summa > 1000000:
    print("20% chegirma bor, tabriklaymiz!")
elif 500000 <= summa <= 1000000:
    print("10% chegirma bor")
elif 100000 <= summa < 500000:
    print("5% chegirma bor")
else: # summa < 100000
    print("Chegirma yo‘q")

# 3 - misol
soat = int(input("Hozirgi soatni kiriting (0-23): "))

if 6 <= soat < 12:
    print("Ertalab, kofe iching!")
elif 12 <= soat < 18:
    print("Tushlik vaqti!")
elif 18 <= soat < 23:
    print("Kechki ovqat va dam olish vaqti.")
else: # 23 <= soat < 6 (yoki soat 23, 0, 1, 2, 3, 4, 5)
    print("Uxlash vaqti!")

# 4 - misol
foiz = int(input("Batareya foizini kiriting (0-100): "))

if foiz > 80:
    print("Batareya yaxshi holatda!")
elif 50 <= foiz <= 80:
    print("Batareya o‘rtacha, ehtiyot bo‘ling.")
elif 20 <= foiz < 50:
    print("Batareya kam, zaryad qiling!")
else: # foiz < 20
    print("Batareya juda kam, darhol zaryad qiling!")

# 5 - misol
masofa = float(input("Masofani kiriting (km): "))

if masofa < 2:
    print("Piyoda yuring!")
elif 2 <= masofa <= 10:
    print("Velosipedda boring!")
elif 10 < masofa <= 50:
    print("Avtobusda boring!")
else: # masofa > 50
    print("Poyezd yoki mashina tanlang!")
