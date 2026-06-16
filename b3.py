class MemberCard:
    point_value_vnd = 1000

    def __init__(self, card_id, name):
        self.card_id = card_id
        self.name = name.title()
        self.__points = 0
        self.__tier = "Standard"

    @property
    def points(self):
        return self.__points

    @property
    def tier(self):
        return self.__tier

    def earn_points(self, bill_amount):
        earned = bill_amount // 10000
        self.__points += earned

        upgraded = False

        if self.__points >= 100 and self.__tier != "VIP":
            self.__tier = "VIP"
            upgraded = True

        return earned, upgraded

    def redeem_points(self, points_to_use):
        if points_to_use <= 0:
            return False, 0

        if points_to_use > self.__points:
            return False, 0

        self.__points -= points_to_use

        discount = (
            points_to_use *
            MemberCard.point_value_vnd
        )

        return True, discount

    @classmethod
    def update_point_value(cls, new_value):
        if new_value > 0:
            cls.point_value_vnd = new_value

    @staticmethod
    def is_valid_card_id(card_id):
        if len(card_id) != 4:
            return False

        if not card_id.startswith("RC"):
            return False

        if not card_id[2:].isdigit():
            return False

        return True


cards_database = [
    MemberCard("RC01", "Nguyen Van A"),
    MemberCard("RC02", "Tran Thi B")
]

cards_database[0].earn_points(1500000)
cards_database[1].earn_points(200000)


def find_card(card_id):
    for card in cards_database:
        if card.card_id == card_id:
            return card
    return None


while True:
    print("\n===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====")
    print("1. Xem danh sách thẻ thành viên")
    print("2. Đăng ký thẻ mới")
    print("3. Khách mua hàng (Tích điểm)")
    print("4. Khách dùng điểm (Đổi ưu đãi)")
    print("5. Cập nhật tỷ giá quy đổi điểm")
    print("6. Thoát chương trình")
    print("================================================")

    choice = input("Chọn chức năng (1-6): ").strip()

    if choice == "1":
        print("\n--- DANH SÁCH THẺ THÀNH VIÊN ---")

        if not cards_database:
            print("Chưa có dữ liệu.")
            continue

        for index, card in enumerate(cards_database, start=1):
            print(
                f"{index}. "
                f"Mã: {card.card_id} | "
                f"Tên: {card.name:<20} | "
                f"Điểm: {card.points:<5} | "
                f"Hạng: {card.tier}"
            )

    elif choice == "2":
        print("\n--- ĐĂNG KÝ THẺ THÀNH VIÊN MỚI ---")

        card_id = input("Nhập mã thẻ: ").strip()

        if find_card(card_id):
            print("\nMã thẻ đã tồn tại trong hệ thống!")
            print("Vui lòng kiểm tra lại.")
            continue

        if not MemberCard.is_valid_card_id(card_id):
            print("Mã thẻ không hợp lệ!")
            continue

        name = input("Nhập tên khách hàng: ").strip()

        new_card = MemberCard(card_id, name)
        cards_database.append(new_card)

        print("\nĐăng ký thẻ thành viên thành công!")
        print(f"Mã thẻ: {new_card.card_id}")
        print(f"Tên khách hàng: {new_card.name}")
        print(f"Điểm ban đầu: {new_card.points}")
        print(f"Hạng thẻ: {new_card.tier}")

    elif choice == "3":
        print("\n--- KHÁCH MUA HÀNG - TÍCH ĐIỂM ---")

        card_id = input("Nhập mã thẻ: ").strip()

        card = find_card(card_id)

        if not card:
            print("Không tìm thấy thẻ!")
            continue

        try:
            bill_amount = int(
                input("Nhập tổng tiền hóa đơn: ")
            )

            if bill_amount <= 0:
                print("Hóa đơn phải lớn hơn 0.")
                continue

        except ValueError:
            print("Dữ liệu không hợp lệ!")
            continue

        earned, upgraded = card.earn_points(
            bill_amount
        )

        print(f"\nKhách hàng: {card.name}")
        print(f"Hóa đơn: {bill_amount:,} VNĐ")
        print(f"Số điểm được tích: {earned}")
        print(f"Tổng điểm hiện tại: {card.points}")

        if upgraded:
            print(
                "\nChúc mừng! Khách hàng đã được "
                "nâng hạng lên VIP."
            )

        print(f"Hạng thẻ hiện tại: {card.tier}")

    elif choice == "4":
        print("\n--- KHÁCH DÙNG ĐIỂM - ĐỔI ƯU ĐÃI ---")

        card_id = input("Nhập mã thẻ: ").strip()

        card = find_card(card_id)

        if not card:
            print("Không tìm thấy thẻ!")
            continue

        try:
            points_to_use = int(
                input(
                    "Nhập số điểm muốn sử dụng: "
                )
            )

        except ValueError:
            print("Dữ liệu không hợp lệ!")
            continue

        success, discount = (
            card.redeem_points(points_to_use)
        )

        if success:
            print(
                f"\nĐã trừ {points_to_use} điểm."
            )
            print(
                f"Khách hàng được giảm giá "
                f"{discount:,} VNĐ vào hóa đơn!"
            )
            print(
                f"Số điểm còn lại: "
                f"{card.points}"
            )
            print(
                f"Hạng thẻ hiện tại: "
                f"{card.tier}"
            )
        else:
            print("\nKhông thể đổi điểm!")
            print(
                "Số điểm muốn sử dụng vượt quá "
                "số điểm hiện có."
            )
            print(
                f"Điểm hiện tại của khách: "
                f"{card.points}"
            )
            print(
                f"Điểm sau giao dịch: "
                f"{card.points}"
            )

    elif choice == "5":
        print(
            "\n--- CẬP NHẬT TỶ GIÁ QUY ĐỔI ĐIỂM ---"
        )

        print(
            f"Tỷ giá hiện tại: "
            f"1 điểm = "
            f"{MemberCard.point_value_vnd:,} VNĐ"
        )

        try:
            new_value = int(
                input(
                    "Nhập tỷ giá mới cho 1 điểm: "
                )
            )

            if new_value <= 0:
                print(
                    "Tỷ giá phải lớn hơn 0."
                )
                continue

        except ValueError:
            print("Dữ liệu không hợp lệ!")
            continue

        MemberCard.update_point_value(
            new_value
        )

        print(
            "\nCập nhật tỷ giá thành công!"
        )
        print(
            f"Tỷ giá mới: "
            f"1 điểm = "
            f"{MemberCard.point_value_vnd:,} VNĐ"
        )

    elif choice == "6":
        print(
            "\nCảm ơn bạn đã sử dụng hệ thống "
            "thẻ thành viên Rikkei Coffee!"
        )
        break

    else:
        print(
            "Vui lòng chọn từ 1 đến 6."
        )

""" 
# PHẦN 1. PHÂN TÍCH THIẾT KẾ (CODE REVIEW & ARCHITECTURE)

## 1. Tại sao point_value_vnd là Class Attribute?

point_value_vnd là quy định chung của toàn bộ hệ thống.

Ví dụ:

1 điểm = 1.000 VNĐ

Tất cả thẻ thành viên đều sử dụng cùng một tỷ giá này.

Do đó nên khai báo:

class MemberCard:
    point_value_vnd = 1000

Nếu khai báo trong **init**:

self.point_value_vnd = 1000

thì mỗi đối tượng sẽ có một bản sao riêng.

Khi ban giám đốc thay đổi tỷ giá từ 1.000 lên 2.000 VNĐ, hệ thống phải cập nhật từng thẻ một, rất khó quản lý và dễ gây sai lệch dữ liệu.

Vì vậy point_value_vnd phải là Class Attribute và được cập nhật bằng @classmethod.

## 2. Tại sao is_valid_card_id dùng @staticmethod?

Hàm kiểm tra mã thẻ chỉ nhận:

card_id

và không sử dụng:

self
cls

Ví dụ:

MemberCard.is_valid_card_id("RC01")

Hàm chỉ kiểm tra định dạng chuỗi nên không cần tạo object trước.

Nếu dùng Instance Method thì phải tạo một thẻ thành viên rồi mới kiểm tra mã thẻ, điều này không hợp lý vì mã thẻ phải được kiểm tra trước khi tạo object.

## 3. Encapsulation (__points) giải quyết vấn đề gì?

Điểm tích lũy là dữ liệu quan trọng của cửa hàng.

Nếu để public:

card.points = 100000

hoặc:

card.points = -50

thì nhân viên có thể tự ý sửa điểm.

Điều này gây:

* Gian lận điểm thưởng.
* Sai lệch dữ liệu khách hàng.
* Sai báo cáo kinh doanh.

Sử dụng:

self.__points

giúp che giấu dữ liệu.

Điểm chỉ được thay đổi thông qua:

earn_points()
redeem_points()

đảm bảo đúng quy trình nghiệp vụ.
 """