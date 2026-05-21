amount_class = int(input('Nhập số lượng phòng học: '))
if amount_class <= 0:
    print('Số lượng phòng không hợp lệ')
    exit()

    
for i in range(amount_class):
    print('Lớp',amount_class)
    amount_chair_in_class = int(input('Số lượng hàng ghế: '))
    amount_chair_on_row = int(input('Số lượng ghế trên mỗi hàng: '))
    for j in range(amount_chair_in_class):
        for k in range(amount_chair_on_row):
            print('*',end='')
        print()
