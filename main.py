MAX_CHANCE = 5
SECRET_NUMBER = 27
flag = 0
for i in range (1, MAX_CHANCE +1,):
    your_choice = int(input(f"Lượt đoán {i} - Nhập số của bạn: "))
    if(your_choice == SECRET_NUMBER):
        print("=> Chúc mừng ! Bạn đã đoán chính xác mã số may mắn")
        flag = 1
        break
    elif (your_choice > SECRET_NUMBER):
        print("Gợi ý: Số của bạn lớn hơn số may mắn!")
    else:
        print("Gợi ý: Số của bạn nhỏ hơn số may mắn!")
    if(MAX_CHANCE == i):
        break
if flag == 0:
    print("Bạn đã hết lượt đoán!!!")