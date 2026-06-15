class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        self.__points = 0
        self.points = points

    @property
    def points(self):
        return self.__points

    @points.setter
    def points(self, value):
        if isinstance(value, int) and value >= 0:
            self.__points = value
        else:
            print("Dữ liệu điểm không hợp lệ!")

    # Cộng điểm
    def add_points(self, amount):
        if isinstance(amount, int) and amount > 0:
            self.__points += amount

    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000


card1 = MemberCard("Le Van C", 100)

print("=== Điểm ban đầu ===")
print(f"Khách hàng: {card1.customer_name}")
print(f"Điểm: {card1.points}")

# nhập sai dữ liệu
print("\n=== Thử gán điểm âm ===")
card1.points = -50
print(f"Điểm hiện tại: {card1.points}")

# nhập chuỗi
print("\n=== Thử gán điểm bằng chuỗi ===")
card1.points = "một trăm"
print(f"Điểm hiện tại: {card1.points}")

# voucher trực tiếp từ Class
print("\n=== Kiểm tra Voucher ===")
result = MemberCard.is_eligible_for_voucher(250000)
print(f"Hóa đơn 250000 VNĐ có được tặng Voucher không? {result}")