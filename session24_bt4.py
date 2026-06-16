class Drink:
    def __init__(self, code, name, price):
        self.code = code
        self.name = name
        self.__price = price
        self.is_available = True

    @property
    def price(self):
        return self.__price

    def toggle_available(self):
        self.is_available = not self.is_available


# Dữ liệu khởi tạo
menu = [
    Drink("CF01", "Cà phê sữa", 35000),
    Drink("TS01", "Trà sữa matcha", 45000),
    Drink("TD01", "Trà đào cam sả", 40000)
]

while True:
    print("\n=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===")
    print("1. Xem danh sách đồ uống")
    print("2. Thêm đồ uống mới")
    print("3. Cập nhật trạng thái kinh doanh")
    print("4. Thoát chương trình")
    print("==============================================")

    choice = input("Chọn chức năng (1-4): ")

    # Chức năng 1
    if choice == "1":
        print("\n--- DANH SÁCH ĐỒ UỐNG ---")
        print(f"{'Mã món':<8} | {'Tên món':<20} | {'Giá bán':<10} | Trạng thái")
        print("-" * 60)

        for drink in menu:
            status = "Đang bán" if drink.is_available else "Ngừng bán"
            print(f"{drink.code:<8} | {drink.name:<20} | {drink.price:<10} | {status}")

    # Chức năng 2
    elif choice == "2":
        code = input("Nhập mã món: ").strip().upper()

        exist = False
        for drink in menu:
            if drink.code == code:
                exist = True
                break

        if exist:
            print("Mã món đã tồn tại trong hệ thống!")
        else:
            name = input("Nhập tên món: ").strip()

            try:
                price = int(input("Nhập giá bán: "))

                if price <= 0:
                    print("Giá bán không hợp lệ!")
                else:
                    new_drink = Drink(code, name, price)
                    menu.append(new_drink)
                    print(f"Thành công: Đã thêm món {name} vào thực đơn!")

            except ValueError:
                print("Giá bán không hợp lệ!")

    # Chức năng 3
    elif choice == "3":
        code = input("Nhập mã món cần cập nhật: ").strip().upper()

        found = None

        for drink in menu:
            if drink.code == code:
                found = drink
                break

        if found:
            found.toggle_available()

            status = "Đang bán" if found.is_available else "Ngừng bán"

            print(f"Đã cập nhật trạng thái món {code}.")
            print(f"Trạng thái hiện tại: {status}")

        else:
            print("Không tìm thấy món có mã này!")

    # Chức năng 4
    elif choice == "4":
        print("Cảm ơn bạn đã sử dụng hệ thống quản lý thực đơn Rikkei Coffee!")
        break

    else:
        print("Lựa chọn không hợp lệ!")