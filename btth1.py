
# INPUT
# - Người dùng chọn chức năng từ menu (1 -> 5)
# - Mã sản phẩm (str)
# - Tên sản phẩm (str)
# - Số lượng sản phẩm (int)
# - Đơn giá sản phẩm (int)

# OUTPUT
# - Hiển thị danh sách sản phẩm trong giỏ hàng
# - Tổng số lượng sản phẩm
# - Tổng tiền giỏ hàng
# - Thông báo thêm, cập nhật hoặc xóa sản phẩm thành công
# - Thông báo lỗi khi dữ liệu nhập vào không hợp lệ

# Cấu trúc dữ liệu:
# - Sử dụng List chứa các Dictionary để lưu thông tin sản phẩm.
# - Mỗi sản phẩm gồm:
#   + id: mã sản phẩm
#   + name: tên sản phẩm
#   + number: số lượng
#   + price: đơn giá

# Các chức năng chính:
# 1. Xem giỏ hàng:
#    - Duyệt danh sách sản phẩm.
#    - Tính thành tiền từng sản phẩm.
#    - Tính tổng số lượng và tổng tiền.

# 2. Thêm sản phẩm:
#    - Kiểm tra mã sản phẩm đã tồn tại hay chưa.
#    - Nếu tồn tại: cộng dồn số lượng.
#    - Nếu chưa tồn tại: nhập đầy đủ thông tin và thêm mới.

# 3. Cập nhật số lượng:
#    - Tìm sản phẩm theo mã.
#    - Nếu tìm thấy thì cập nhật số lượng mới.

# 4. Xóa sản phẩm:
#    - Tìm sản phẩm theo mã.
#    - Nếu tồn tại thì xóa khỏi danh sách.

# 5. Thoát chương trình:
#    - Kết thúc vòng lặp.

# Kiểm tra dữ liệu:
# - Dùng try-except để kiểm tra dữ liệu số.
# - Số lượng phải > 0 khi thêm sản phẩm.
# - Giá sản phẩm phải > 0.
# - Lựa chọn menu phải nằm trong khoảng 1-5.
# - Mã sản phẩm được chuẩn hóa bằng strip() và upper().

# Bắt đầu chương trình
# Khởi tạo danh sách cart_items
# Lặp vô hạn:
#     Hiển thị menu
#     Nhập lựa chọn
#     Nếu lựa chọn = 1:
#         Hiển thị toàn bộ sản phẩm
#         Tính tổng số lượng
#         Tính tổng tiền
#     Nếu lựa chọn = 2:
#         Nhập mã sản phẩm
#         Nếu mã đã tồn tại:
#             Nhập số lượng cần thêm
#             Cộng vào số lượng hiện có
#         Ngược lại:
#             Nhập tên sản phẩm
#             Nhập số lượng
#             Nhập đơn giá
#             Thêm sản phẩm vào danh sách
#     Nếu lựa chọn = 3:
#         Nhập mã sản phẩm cần cập nhật
#         Nếu tìm thấy:
#             Nhập số lượng mới
#             Cập nhật số lượng
#         Nếu không tìm thấy:
#             Thông báo lỗi
#     Nếu lựa chọn = 4:
#         Nhập mã sản phẩm cần xóa
#         Nếu tìm thấy:
#             Xóa sản phẩm khỏi danh sách
#         Nếu không tìm thấy:
#             Thông báo lỗi
#     Nếu lựa chọn = 5:
#         Hiển thị thông báo thoát
#         Kết thúc chương trình



cart_items = [
    {
        'id': 'P001',
        "name": "Dien thoai iPhone 15",
        "number": 1,
        "price": 25000000
    },
    {
        "id": "P002",
        "name": "Op lung Silicon", 
        "number": 2, 
        "price": 150000
    }
]


while True:
    print('''
        ==============================================================
                        SHOPEE CART MANAGEMENT SYSTEM
        ==============================================================
        1. Xem chi tiết giỏ hàng & Tính tổng tiền
        2. Thêm sản phẩm mới / cộng dồn số lượng
        3. Cập nhật số lượng của một sản phẩm
        4. Xóa sản phẩm khỏi hàng
        5. Thoát chương trình
        =============================================================
    ''')
    while True:
        try:
            choice = int(input('Nhập lựa chọn:'))
            if choice < 0 or choice > 5:
                print('Bạn nhập sai yêu cầu chức năng - Xin vui lòng nhập lại')
            else:
                break
        except:
            print('Bạn phải nhập số nguyên - Xin vui lòng nhập lại')
    match choice:
        case 1:
            print('-----------------------------------------CHI TIẾT GIỎ HÀNG---------------------------------------------')

            print(f'{"STT":<5} | {"Mã SP":<10} | {"Tên Sản Phẩm":<25} | {"SL":<5} | {"Đơn Giá":<15} | {"Thành Tiền":<15}')

            total_price = 0
            total_quantity = 0
            for index, values in enumerate(cart_items, start=1):
                price_first = values["number"] * values["price"]
                total_price += price_first
                total_quantity += values['number']
                print(
                    f'{index:<5} | '
                    f'{values["id"]:<10} | '
                    f'{values["name"]:<25} | '
                    f'{values["number"]:<5} | '
                    f'{values["price"]:<15} | '
                    f'{price_first:<15}'
                )

            print('-' * 90)
            print(f'Tổng số lượng sản phẩm trong giỏ: {total_quantity}')
            print(f'Tổng tiền giỏ hàng: {total_price} VND')
        case 2:
            while True:
                id_input = input('Nhập mã sản phẩm: ').strip().upper()
                found = False
                for values in cart_items:
                    if values['id'] == id_input:
                        found = True
                        print('Mã sản phẩm đã tồn tại - Xin vui lòng nhập số lượng cần thêm')
                        while True:
                            try:
                                quantity_input = int(input('Nhập số lượng sản phẩm: '))
                                if quantity_input <= 0:
                                    print('Số lượng không hợp lệ - Xin vui lòng nhập lại')
                                else:
                                    break
                            except:
                                print('Bạn phải nhập số nguyên dương vào đây - Xin vui lòng nhập lại')
                        values['number'] += quantity_input
                        print('Cập nhật số lượng thành công!')
                        break
                if not found:
                    name_input = input('Nhập tên sản phẩm: ')
                    while True:
                        try:
                            quantity_input = int(input('Nhập số lượng sản phẩm: '))
                            if quantity_input <= 0:
                                print('Số lượng không hợp lệ - Xin vui lòng nhập lại')
                            else:
                                break
                        except:
                            print('Bạn phải nhập số nguyên dương vào đây - Xin vui lòng nhập lại')
                    while True:
                        try:
                            price_input = int(input('Nhập đơn giá sản phẩm: '))
                            if price_input <= 0:
                                print('Giá tiền không hợp lệ - Xin vui lòng nhập lại')
                            else:
                                break
                        except:
                            print('Bạn phải nhập số nguyên dương - Xin vui lòng nhập lại')
                    cart_items.append({
                        'id': id_input,
                        'name': name_input,
                        'number': quantity_input,
                        'price': price_input
                    })
                    print('Thêm sản phẩm thành công!')
                break
        case 3:
            while True:
                found = False
                id_update = input('Nhập mã sản phẩm cần thay đổi:').strip().upper()
                for values in cart_items:
                    if id_update == values['id']:
                        while True:
                            try:
                                number_update = int(input('Nhập số lượng để update:'))
                                if number_update < 0:
                                    print('Số lượng không hợp lệ - Xin vui lòng nhập lại')
                                else:
                                    found = True
                                    values['number'] = number_update
                                    print('Bạn đã cập nhật thành công')
                                    break
                            except:
                                print('Bạn phải nhập số nguyên - Xin vui lòng nhập lại')
                    break
                if found == True:
                    break
                else:
                    print('Bạn không nhập đúng mã sản phẩm.')
        case 4:
            while True:
                found = False
                id_delete = input('Nhập mã sản phẩm cần xóa:').strip().upper()
                for values in cart_items:
                    if id_delete == values['id']:
                        cart_items.remove(values)
                        print('Đã xóa thành công')
                        break
                    else:
                        found = True
                        break
                if found == False:
                    break
        case 5:
            print('Thoát chương trình')
            break
        case _:
            print('Bạn nhập sai chức năng - Xin vui lòng nhập lại')