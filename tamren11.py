# ایجاد سالن سینما
print("سالن سینما")
r = int(input("تعداد ردیف: "))
c = int(input("تعداد ستون: "))

# ساخت صندلی‌ها (همه خالی=0)
seats = [[0]*c for i in range(r)]
print("سالن آماده است!\n")

while True:
    print("\n--- منو ---")
    print("1 - نمایش صندلی‌ها")
    print("2 - رزرو")
    print("3 - لغو رزرو")
    print("4 - تعداد صندلی‌ها")
    print("5 - درآمد")
    print("6 - خروج")
    
    op = input("انتخاب: ")
    
    # نمایش صندلی‌ها
    if op == '1':
        for row in seats:
            print(' '.join(str(x) for x in row))
    
    # رزرو
    elif op == '2':
        rr = int(input("ردیف: ")) - 1
        cc = int(input("ستون: ")) - 1
        if seats[rr][cc] == 0:
            seats[rr][cc] = 1
            print("رزرو شد")
        else:
            print("پر است")
    
    # لغو
    elif op == '3':
        rr = int(input("ردیف: ")) - 1
        cc = int(input("ستون: ")) - 1
        if seats[rr][cc] == 1:
            seats[rr][cc] = 0
            print(" لغو شد")
        else:
            print(" قبلاً خالی است")
    
    #  تعداد
    elif op == '4':
        empty = sum(row.count(0) for row in seats)
        full = sum(row.count(1) for row in seats)
        print(f"خالی: {empty}")
        print(f"پر: {full}")
    
    #درآمد
    elif op == '5':
        full = sum(row.count(1) for row in seats)
        money = full * 120000
        print(f"بلیط فروخته شده: {full}")
        print(f"درآمد: {money} تومان")
    
    # خروج
    elif op == '6':
        print("خداحافظ!")
        break
    else:
        print("عدد 1 تا 6 وارد کن")