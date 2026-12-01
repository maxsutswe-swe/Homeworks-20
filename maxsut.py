# 1. 1 dan 10 gacha sonlar
son = 1
while son <= 10:
    print(son)
    son += 1

# 2. 1 dan 20 gacha juft sonlar
son = 1
while son <= 20:
    if son % 2 == 0:
        print(son)
    son += 1

# 3. 1 dan 5 gacha kvadratlari
son = 1
while son <= 5:
    print(son, "ning kvadrati:", son ** 2)
    son += 1

# 4. 10 dan 1 gacha teskari sanash
son = 10
while son >= 1:
    print(son)
    son -= 1

# 5. Son kiritish (0 kirguncha)
while True:
    son = int(input("Son kiriting: "))
    if son > 0:
        print("Musbat son")
    elif son < 0:
        print("Manfiy son")
    else:
        print("Dastur tugadi!")
        break

# 6. Sardor uchraganda break
names = ["Ali", "Vali", "Sardor", "Aziz", "Malika"]
for name in names:
    if name == "Sardor":
        break
    print(name)

# 7. Manfiy sonlarni continue bilan tashlash
numbers = [5, -3, 8, -1, 10, 4]
for son in numbers:
    if son < 0:
        continue
    print(son)

# 8. Sonlarni qo'shish (100 dan oshsa break)
numbers = [10, 20, 30, 50, 40, 15]
yigindi = 0
for son in numbers:
    yigindi += son
    print(yigindi)
    if yigindi > 100:
        print("Yig'indi 100 dan oshdi!")
        break

# 9. Cheksiz menyu
while True:
    print("1. Salom")
    print("2. Chiqish")
    tanlov = input("Tanlang: ")

    if tanlov == "1":
        print("Salom!")
    elif tanlov == "2":
        print("Dastur tugadi!")
        break

# 10. List ichidagi sonlarni tekshirish
sonlar = [10, -5, 20, 0, 30, -8, 40]
for son in sonlar:
    if son < 0:
        continue
    if son == 0:
        break
    print(son)