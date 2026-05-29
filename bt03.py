product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]
while True:
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")
    if choice == "1":

        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")

        else:
            print("\nDanh sách sản phẩm hiện tại:")

            index = 1

            for product in product_list:
                print(
                    str(index) +
                    ". Mã SP: " + product["product_id"] +
                    " | Tên: " + product["product_name"] +
                    " | Giá: " + str(product["price"]) +
                    " | Số lượng: " + str(product["quantity"])
                )

                index += 1
    elif choice == "2":

        product_id = input("Nhập mã sản phẩm: ")
        product_id = product_id.strip().upper()
        is_exist = False

        for product in product_list:
            if product["product_id"] == product_id:
                is_exist = True

        if is_exist:
            print("Mã sản phẩm bị trùng")

        else:
            product_name = input("Nhập tên sản phẩm: ")

            price = input("Nhập giá sản phẩm: ")
            quantity = input("Nhập số lượng sản phẩm: ")
            if (
                price.isdigit()
                and quantity.isdigit()
                and int(price) > 0
                and int(quantity) > 0
            ):

                new_product = {
                    "product_id": product_id,
                    "product_name": product_name,
                    "price": int(price),
                    "quantity": int(quantity)
                }

                product_list.append(new_product)

                print("Thêm sản phẩm thành công")

            else:
                print("Giá/Số lượng không hợp lệ")
    elif choice == "3":

        update_id = input("Nhập mã sản phẩm cần cập nhật: ")
        update_id = update_id.strip().upper()

        found = False

        for product in product_list:

            if product["product_id"] == update_id:

                found = True

                new_name = input("Nhập tên mới: ")

                new_price = input("Nhập giá mới: ")
                new_quantity = input("Nhập số lượng mới: ")

                if (
                    new_price.isdigit()
                    and new_quantity.isdigit()
                    and int(new_price) > 0
                    and int(new_quantity) > 0
                ):

                    product["product_name"] = new_name
                    product["price"] = int(new_price)
                    product["quantity"] = int(new_quantity)

                    print("Cập nhật sản phẩm thành công")

                else:
                    print("Giá/Số lượng không hợp lệ")

        if found == False:
            print("Không tìm thấy mã sản phẩm cần cập nhật!")

    elif choice == "4":

        delete_id = input("Nhập mã sản phẩm cần xóa: ")
        delete_id = delete_id.strip().upper()

        found = False

        for product in product_list:

            if product["product_id"] == delete_id:

                product_list.remove(product)

                found = True

                print("Xóa sản phẩm thành công")

                break

        if found == False:
            print("Không tìm thấy mã sản phẩm cần xoá!")
    elif choice == "5":

        print("Thoát chương trình.")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")