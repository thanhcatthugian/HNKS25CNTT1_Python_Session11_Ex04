product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

while True:
    check_decision = input("===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====\n"
                           "1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho\n"
                           "2. Bán sản phẩm cho khách hàng\n"
                           "3. Nhập thêm hàng vào kho\n"
                           "4. Xem báo cáo doanh thu\n"
                           "5. Thoát chương trình\n"
                           "Lựa chọn(1-5): "
                           )
    if check_decision.isalpha():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
    else:
        decision = int(check_decision)
        match decision:
            case 1:
                if len(product_list) <= 0:
                    print("Danh sách sản phẩm hiện đang trống")
                else:
                    for i in product_list:
                        if i["quantity"] <= 0:
                            judge = "Hết hàng"
                        elif i["quantity"] <=5:
                            judge = "Sắp hết hàng"
                        elif i["quantity"] > 5:
                            judge = "Còn hàng"
                        print(f"Mã SP: {i["product_id"]} | Tên: {i["product_name"]} | Giá: {i["price"]} | Tồn kho: {i["quantity"]} | Đã bán: {i["sold"]} | Trạng thái: {judge}")
            case 2:
                found = False
                while True:
                    sell_id = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()
                    for i in product_list:
                        if sell_id == i["product_id"]:
                            found = True
                            while True:
                                sell_quant = int(input("Nhập số lượng khách mua:"))
                                if sell_quant <0:
                                    print("Số lượng bán cần phải là số dương")
                                elif sell_quant > i["quantity"]:
                                    print("Số lượng mua đang vượt quá số lượng tồn kho")
                                else:
                                    i["quantity"] -=sell_quant
                                    i["sold"] += sell_quant
                                    print(f"Số tiền cần thanh toán: {i['price'] * sell_quant:,} VND")
                                    break
                    if not found:
                        print("Mã sản phẩm không tồn tại")        
                    if found:
                        break        
            case 3:
                found = False
                while True:
                    add_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()
                    for i in product_list:
                        if add_id == i["product_id"]:
                            found =True
                            while True:
                                add_quant = int(input("Nhập số lượng nhập thêm: "))
                                if add_quant <0:
                                    print("Số lượng nhập vào cần là số dương")
                                else:
                                    i["quantity"]+=add_quant
                                    break
                    if not found:
                        print("Mã sản phẩm không tồn tại")
                    if found:
                        print("Đã thành công tăng số lượng sản phẩm")
                        break
            case 4:
                if len(product_list) <=0:
                    print("Danh sách sản phẩm hiện đang trống")
                else:
                    total_income = 0
                    max = -9**10
                    found =False
                    print("===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
                    for i in product_list:
                        if i["sold"] >0:
                            found = True
                            print(f"{product_list.index(i)+ 1}. {i['product_name']}    | Đã bán: {i['sold']}   | Doanh thu: {i['price'] * i['sold']}")
                            total_income+=i["price"]*i["sold"]
                            if max < i["price"] * i["sold"]:
                                max = i["price"]*i["sold"]
                                best_seller = i["product_name"]
                    if found:
                        print(f"Tổng doanh thu: {total_income:,} VND")
                        print(f"Sản phẩm bán chạy nhất: {best_seller}")
                    else:
                        print("Chưa có doanh thu phát sinh.")
            case 5: 
                print("Thoát chương trình")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

'''
Cách giải quyết những bẫy dữ liệu được đưa ra:
Bẫy 1 — Người dùng nhập mã sản phẩm bị thừa khoảng trắng hoặc viết thường
    Sử dụng strip kèm theo upper ngay sau biến nhập để có thể xóa khoảng trắng thừa và tránh việc viết thường của người dùng
Bẫy 2 — Bán/Nhập kho sản phẩm không tồn tại
    sử dụng vòng lặp for kêtys hợp với if-else để so sánh mã sản phẩm người dùng nhập vào với giá trị của key mã sản phẩm. Nếu như nhau, 
    thì tiếp tục cho bán/nhập kho sản phẩm. Nếu không, thông báo mã sản phẩm không tồn tại
Bẫy 3 — Nhập số lượng mua/Nhập kho không hợp lệ
    sử dụng if-else để kiểm tra liệu giá và số lượng nhập vào có lớn hơn hoặc bằng 0 không. Nếu đúng thì cho mua / nhập thêm sản phẩm
    nếu không, thông báo lỗi và cho nhập lại
Bẫy 4 — Nhập số lượng mua vượt quá tồn kho
    sử dụng if-else và vòng lặp for để kiểm tra giá trị của key chứa số lượng tồn kho tại vị trí i có giá trị nhỏ hơn số lượng người dùng nhập vào cho việc bán đi 
    không. Nếu có, thông báo rằng số lượng tồn kho không đủ cho việc mua, nếu không, tiến hành bán đi
Bẫy 5 — Nhập sai lựa chọn menu
    sử dụng if-else kết hợp với isalpha để kiểm tra chữ cái. Nếu không phải gán lại kiểu giá trị về int cho biến chọn menu, sử dụng match case
    để kiểm tra những trường hợp không có còn lại 
'''