# Phân tích Input/Output

# Input:
# - Lựa chọn menu (1-5)
# - Mã sản phẩm (string)
# - Số lượng mua (số nguyên dương)
# - Số lượng nhập kho (số nguyên dương)

# Output:
# - Danh sách sản phẩm và trạng thái tồn kho
# - Thông báo bán hàng thành công
# - Số tiền khách cần thanh toán
# - Thông báo nhập kho thành công
# - Báo cáo doanh thu
# - Các thông báo lỗi khi dữ liệu không hợp lệ


# Đề xuất giải pháp

# - Sử dụng list để lưu danh sách sản phẩm
# - Mỗi sản phẩm được lưu dưới dạng dictionary
# - Dùng vòng lặp while True để hiển thị menu
# - Dùng match-case để xử lý từng chức năng
# - Dùng strip() và upper() để chuẩn hóa mã sản phẩm
# - Dùng isdigit() để kiểm tra số lượng mua và nhập kho
# - Dùng vòng lặp for để tìm sản phẩm theo mã
# - Khi bán hàng:
#   + Trừ tồn kho
#   + Tăng số lượng đã bán
#   + Tính tiền thanh toán
# - Khi nhập kho:
#   + Cộng thêm số lượng vào tồn kho
# - Khi xem báo cáo:
#   + Tính doanh thu từng sản phẩm
#   + Tính tổng doanh thu
#   + Tìm sản phẩm bán chạy nhất


# Thiết kế thuật toán

# Bước 1:
# Khởi tạo danh sách sản phẩm mẫu

# Bước 2:
# Hiển thị menu chức năng

# Bước 3:
# Người dùng nhập lựa chọn

# Bước 4:
# Nếu chọn 1:
# - Duyệt danh sách sản phẩm
# - Xác định trạng thái tồn kho
# - Hiển thị thông tin sản phẩm

# Bước 5:
# Nếu chọn 2:
# - Nhập mã sản phẩm và số lượng mua
# - Chuẩn hóa mã sản phẩm
# - Kiểm tra dữ liệu hợp lệ
# - Tìm sản phẩm theo mã
# - Kiểm tra tồn kho
# - Cập nhật tồn kho và số lượng đã bán
# - Tính tiền thanh toán

# Bước 6:
# Nếu chọn 3:
# - Nhập mã sản phẩm và số lượng nhập kho
# - Chuẩn hóa mã sản phẩm
# - Kiểm tra dữ liệu hợp lệ
# - Tìm sản phẩm theo mã
# - Cập nhật tồn kho

# Bước 7:
# Nếu chọn 4:
# - Tính doanh thu từng sản phẩm
# - Tính tổng doanh thu
# - Tìm sản phẩm bán chạy nhất
# - Hiển thị báo cáo

# Bước 8:
# Nếu chọn 5:
# - Thoát chương trình

# Bước 9:
# Nếu nhập ngoài phạm vi 1-5
# - Hiển thị thông báo lỗi
# - Quay lại menu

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
    print("""
1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho
2. Bán sản phẩm cho khách hàng
3. Nhập thêm hàng vào kho
4. Xem báo cáo doanh thu
5. Thoát chương trình
""")

    choice = input("Mời bạn chọn chức năng (1-5): ")

    while not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        choice = input("Mời bạn chọn chức năng (1-5): ")

    choice = int(choice)

    match choice:

        case 1:

            if len(product_list) == 0:
                print("Danh sách sản phẩm hiện đang trống.")

            else:
                stt = 1

                for item in product_list:

                    if item["quantity"] == 0:
                        status = "Hết hàng"
                    elif item["quantity"] <= 5:
                        status = "Sắp hết hàng"
                    else:
                        status = "Còn hàng"

                    print(
                        f"{stt}. Mã SP: {item['product_id']} | "
                        f"Tên: {item['product_name']} | "
                        f"Giá: {item['price']} | "
                        f"Tồn kho: {item['quantity']} | "
                        f"Đã bán: {item['sold']} | "
                        f"Trạng thái: {status}"
                    )

                    stt += 1

        case 2:

            product_id = input(
                "Nhập mã sản phẩm khách muốn mua: "
            ).strip().upper()

            quantity_buy = input(
                "Nhập số lượng khách mua: "
            ).strip()

            if (not quantity_buy.isdigit()
                or int(quantity_buy) <= 0):

                print("Số lượng mua không hợp lệ")
                continue

            quantity_buy = int(quantity_buy)

            found = False

            for item in product_list:

                if item["product_id"] == product_id:

                    found = True

                    if quantity_buy > item["quantity"]:
                        print("Số lượng trong kho không đủ để bán")
                        break

                    item["quantity"] -= quantity_buy
                    item["sold"] += quantity_buy

                    total_price = quantity_buy * item["price"]

                    print(
                        f"Khách cần thanh toán: {total_price}"
                    )

                    break

            if not found:
                print("Không tìm thấy sản phẩm cần bán")

        case 3:

            product_id = input(
                "Nhập mã sản phẩm cần nhập thêm: "
            ).strip().upper()

            quantity_import = input(
                "Nhập số lượng nhập thêm: "
            ).strip()

            if (not quantity_import.isdigit()
                or int(quantity_import) <= 0):

                print("Số lượng nhập kho không hợp lệ")
                continue

            quantity_import = int(quantity_import)

            found = False

            for item in product_list:

                if item["product_id"] == product_id:

                    item["quantity"] += quantity_import

                    found = True

                    print("Nhập kho thành công")
                    break

            if not found:
                print("Không tìm thấy sản phẩm cần nhập kho")

        case 4:

            total_revenue = 0
            best_seller = ""
            max_sold = 0

            total_sold = 0

            for item in product_list:
                total_sold += item["sold"]

            if total_sold == 0:
                print("Chưa có doanh thu phát sinh")

            else:

                print("BÁO CÁO DOANH THU")

                stt = 1

                for item in product_list:

                    revenue = item["price"] * item["sold"]

                    print(
                        f"{stt}. {item['product_name']} | "
                        f"Đã bán: {item['sold']} | "
                        f"Doanh thu: {revenue}"
                    )

                    total_revenue += revenue

                    if item["sold"] > max_sold:
                        max_sold = item["sold"]
                        best_seller = item["product_name"]

                    stt += 1

                print(f"Tổng doanh thu: {total_revenue}")
                print(f"Sản phẩm bán chạy nhất: {best_seller}")

        case 5:

            print("Thoát chương trình.")
            break

        case _:

            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
