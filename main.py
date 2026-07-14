class DeliveryOrder:
    def __init__(self, id, customer_name, delivery_address, distance_km, cost_oer_km,package_weight, extra_fee):
        self.id = id
        self.customer_name = customer_name
        self.delivery_address = delivery_address
        self.distance_km = distance_km
        self.cost_oer_km = cost_oer_km
        self.package_weight = package_weight
        self.extra_fee = extra_fee
        self.total_delivery_fee = 0
        self.classify_type = ""
        self.calculate_delivery_fee()
        self.classify_delivery()
    def calculate_delivery_fee(self):
        self.total_delivery_fee = self.distance_km * self.cost_oer_km + self.extra_fee
    def classify_delivery(self):
        if self.total_delivery_fee < 50000:
            self.classify_type = "Gần"
        elif self.total_delivery_fee < 150000:
            self.classify_type = "Trung bình"
        elif self.total_delivery_fee < 500000:
            self.classify_type = "Xa"
        else:
            self.classify_type = "rất xa"
class DelveryOrderManager:
    def __init__(self):
        self.orders = []

    def validate_input(self, prompt, type_input = "str"):
        while True:
            user_input = input(prompt)
            if not user_input:
                print("không được để trống")
                return
            if type_input == "int":
                try:
                    value = int(user_input)
                    if value < 0 or value > 100:
                        print("phải nhập sô trong khoảng 1->100")
                        continue
                    return value
                except ValueError:
                    print("dữ liệu không hợp lệ")
            if type_input == "float":
                try:
                    value = float(user_input)
                    if value < 0:
                        print("phải nhập số lớn hơn 0")
                        continue
                    return value
                except ValueError:
                    print("dữ liệu không hợp lệ")
            return user_input
    def show_all(self):
        if not self.orders:
            print("danh sách đơn giao hàng đang rỗng!")
            return
        print(
            f"{'mã đơn giao hàng':<20}"
            f"{'Tên khách hàng':<20}"
            f"{'Địa chỉ giao hàng':<20}"
            f"{'Khoảng cách giao hàng':<20}"
            f"{'Đơn giá/km':<20}"
            f"{'Khối lượng kiện hàng':<20}"
            f"{'Phụ phí':<20}"
            f"{'Tổng phí giao hàng':<20}"
            f"{'Phân loại phí giao hàng':<20}"
        )

        for order in self.orders:
            print(
                f"{order.id:<20}"
                f"{order.customer_name:<20}"
                f"{order.delivery_address:<20}"
                f"{order.distance_km:<20}"
                f"{order.cost_oer_km:<20}"
                f"{order.package_weight:<20}"
                f"{order.extra_fee:<20}"
                f"{order.total_delivery_fee:<20}"
                f"{order.classify_type:<20}"
            )

    def add_order(self):
        order_id = self.validate_input("Nhập mã đơn hàng muốn thêm: ", "str").upper().strip()
        for order in self.orders:
            if order_id.lower() == order.id.lower():
                print("mã đơn hàng đã tồn tại")
                return
        order_name = self.validate_input("Nhập tên khách hàng: ", "str")
        order_address = self.validate_input("Nhập địa chỉ giao hàng: ","str")
        order_distance = self.validate_input("Nhập khảng cách giao hàng theo km: ","float")
        order_cost = self.validate_input("nhập đơn giá: ","float")
        order_weiht = self.validate_input("Nhập khối lượng kiện hàng: ","float")
        order_extra = self.validate_input("nhập phụ phí: ","float")
        new_order = DeliveryOrder(
                order_id,
                order_name,
                order_address,
                order_distance,
                order_cost,
                order_weiht,
                order_extra
            )
        self.orders.append(new_order)
        print("Thêm đơn hàng thành công")
    
    def update_order(self):
        if not self.orders:
            print("Không tìm thấy đơn hàng cần cập nhật")
            return
        order_id = self.validate_input("Nhập vào id cần cập nhật: ").upper().strip()
        for order in self.orders:
            if order_id.lower() == order.id.lower():
                print("đã tìm thấy id cần cập nhật")
            order.distance_km = self.validate_input("Nhập khoảng cách mới: ","float")
            order.cost_oer_km = self.validate_input("Nhập đơn giá mới: ","float")
            order.package_weight = self.validate_input("Nhập khối lượng mới: ","float")
            order.extra_fee = self.validate_input("Nhập phụ phí mới: ","float")
            order.calculate_delivery_fee()
            order.classify_delivery()
            print("Cập nhật thành công!")
        else:
                print("không tìm thấy id cần cập nhật")
    
    def delete_order(self):
        if not self.orders:
            print("Không tìm thấy đơn hàng cần xóa")
            return
        order_id = self.validate_input("Nhập vào id cần xóa: ").upper().strip()
        for order in self.orders:
            if order_id.lower() == order.id.lower():
                print("đã tìm thấy id cần xóa")
                conform = input("Bạn có đồng ý xóa không(y/n): ").lower()
                if conform == "y":
                    self.orders.remove(order)
                    print("xóa thành công")
                else:
                    print("hủy yêu cầu xóa")
            else:
                print("không tìm thấy id cần xóa")

    # def seach_order(self):
    #     if not self.orders:
    #         print("không có đơn hàng")
    #         return
    #     keyword = self.validate_input("Nhập từ khóa muốn tìm: ").strip().upper()
    #     found_name = []
    #     for order in self.orders:

            

def menu():
        print("""
            ====================MENU===================
            1. hiển thị danh sách đơn hàng
            2. Thêm đơn giao hàng mới
            3. Cập nhật đơn giao hàng
            4. Xóa đơn giao hàng
            5. Tìm kiếm đơn giao hàng
            6. Thoát
            =========================================== 
        """)
def main():
    manager = DelveryOrderManager()
    while True:
        menu()
        choice = input("Nhập vào lựa chọn của bạn: ")
        match choice:
            case "1":
                manager.show_all()
            case "2":
                manager.add_order()
            case "3":
                manager.update_order()
            case "4":
                manager.delete_order()
            case "5":
                pass
            case "6":
                print("Thoát chương trình thành công")
                break
            case _:
                print("Nhập không đúng dữ liệu")
if __name__ == "__main__":
    main()


