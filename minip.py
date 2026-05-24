laptop_stock = 0
phone_stock = 0
tablet_stock = 0

while True:
    print('\n========== MENU ==========')
    print('1. Xem báo cáo tồn kho')
    print('2. Nhập kho')
    print('3. Xuất kho')
    print('4. Cảnh báo tồn kho thấp')
    print('0. Thoát chương trình')

    choice = int(input('Nhập lựa chọn của bạn: '))

    if choice == 0:
        print('Đã thoát chương trình!')
        break

    elif choice == 1:
        print(f'Laptop : {laptop_stock}')
        print(f'Phone  : {phone_stock}')
        print(f'Tablet : {tablet_stock}')

        print(f'Laptop ({laptop_stock}): ', end='')
        for i in range(laptop_stock):
            print('*', end='')
        print()

        print(f'Phone ({phone_stock}): ', end='')
        for i in range(phone_stock):
            print('*', end='')
        print()

        print(f'Tablet ({tablet_stock}): ', end='')
        for i in range(tablet_stock):
            print('*', end='')
        print()

    elif choice == 2:
        product = int(input('Chọn sản phẩm (1. Laptop / 2.Phone / 3. Tablet) : '))
        while True:
            quantity = int(input('Nhập số lượng cần thêm: '))

            if quantity < 0:
                print('Số lượng không hợp lệ, vui lòng nhập lại!')
                continue

            break

        if product == 1:
            laptop_stock += quantity
            print('Nhập kho Laptop thành công!')

        elif product == 2:
            phone_stock += quantity
            print('Nhập kho Phone thành công!')

        elif product == 3:
            tablet_stock += quantity
            print('Nhập kho Tablet thành công!')

        else:
            print('Sản phẩm không hợp lệ!')

    elif choice == 3:
        product = int(input('Chọn sản phẩm (1. Laptop / 2.Phone / 3. Tablet): '))

        while True:
            quantity = int(input('Nhập số lượng cần xuất: '))

            if quantity < 0:
                print('Số lượng không hợp lệ, vui lòng nhập lại!')
                continue

            break

        if product == 1:
            if quantity > laptop_stock:
                print('Không đủ hàng!')
            else:
                laptop_stock -= quantity
                print('Xuất kho Laptop thành công!')

        elif product == 2:
            if quantity > phone_stock:
                print('Không đủ hàng!')
            else:
                phone_stock -= quantity
                print('Xuất kho Phone thành công!')

        elif product == 3:
            if quantity > tablet_stock:
                print('Không đủ hàng!')
            else:
                tablet_stock -= quantity
                print('Xuất kho Tablet thành công!')
        else:
            print('Sản phẩm không hợp lệ!')

    elif choice == 4:
        if laptop_stock < 10:
            print(f'[CẢNH BÁO] Mặt hàng laptop sắp hết (còn {laptop_stock} sản phẩm)')

        if phone_stock < 10:
            print(f'[CẢNH BÁO] Mặt hàng phone sắp hết (còn {phone_stock} sản phẩm)')

        if tablet_stock < 10:
            print(f'[CẢNH BÁO] Mặt hàng tablet sắp hết (còn {tablet_stock} sản phẩm)')

    else:
        print('Lựa chọn không hợp lệ! Vui lòng nhập lại!')  