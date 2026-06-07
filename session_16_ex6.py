blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]


def display_inventory(inventory):
    print("\n--- DANH SÁCH KHO MÁU ---")

    if len(inventory) == 0:
        print("Kho máu hiện chưa có túi máu nào.")
        return

    print("Mã Túi | Người Hiến | Nhóm Máu | Thể Tích | Ngày Hết Hạn")
    print("-" * 60)

    total_volume = 0

    for bag in inventory:
        data = bag.split("-")

        if data[3] == "":
            blood_type = data[2] + "-"
            volume = int(data[4])
            expiry = data[5]
        else:
            blood_type = data[2]
            volume = int(data[3])
            expiry = data[4]

        total_volume += volume

        print(data[0], "|", data[1], "|", blood_type, "|", str(volume) + " ml", "|", expiry)

    print("-" * 60)
    print("Tổng thể tích máu trong kho:", total_volume, "ml")


def add_blood_bag(inventory):
    print("\n--- NHẬP TÚI MÁU MỚI ---")

    blood_id = input("Nhập mã túi máu mới: ").strip().upper()

    if blood_id == "":
        print("Lỗi: Mã túi máu không được để trống!")
        return

    for bag in inventory:
        if bag.split("-")[0] == blood_id:
            print(f"Lỗi: Mã túi máu {blood_id} đã tồn tại!")
            return

    donor_name = input("Nhập tên người hiến: ").strip().title()

    if donor_name == "":
        print("Lỗi: Tên người hiến không được để trống!")
        return

    blood_type = input("Nhập nhóm máu: ").strip().upper()

    volume = input("Nhập thể tích (ml): ").strip()

    if not volume.isdigit() or int(volume) <= 0:
        print("Lỗi: Thể tích phải là số nguyên lớn hơn 0!")
        return

    expiry = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()

    new_bag = "-".join([blood_id, donor_name, blood_type, volume, expiry])

    inventory.append(new_bag)

    print(f"Thành công: Đã nhập túi máu {blood_id} vào kho!")
    print(new_bag)


def update_expiry(inventory):
    print("\n--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")

    blood_id = input("Nhập mã túi máu cần cập nhật: ").strip().upper()

    if blood_id == "":
        print("Lỗi: Mã túi máu không được để trống!")
        return

    new_expiry = input("Nhập ngày hết hạn mới: ").strip()

    for i in range(len(inventory)):
        data = inventory[i].split("-")

        if data[0] == blood_id:

            if data[3] == "":
                data[5] = new_expiry
            else:
                data[4] = new_expiry

            inventory[i] = "-".join(data)

            print(f"Thành công: Đã cập nhật ngày hết hạn cho túi máu {blood_id}!")
            return

    print(f"Lỗi: Không tìm thấy túi máu {blood_id} trong kho!")


def remove_blood_bag(inventory):
    print("\n--- XUẤT / HỦY TÚI MÁU ---")

    blood_id = input("Nhập mã túi máu cần xuất/hủy: ").strip().upper()

    if blood_id == "":
        print("Lỗi: Mã túi máu không được để trống!")
        return

    for i in range(len(inventory)):
        if inventory[i].split("-")[0] == blood_id:
            inventory.pop(i)
            print(f"Thành công: Đã xuất túi máu {blood_id} khỏi kho!")
            return

    print(f"Lỗi: Không tìm thấy túi máu {blood_id} trong kho!")


def main():
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===")
        print("1. Xem danh sách túi máu trong kho")
        print("2. Nhập túi máu mới")
        print("3. Gia hạn / Sửa ngày hết hạn")
        print("4. Xuất / Hủy túi máu")
        print("5. Thoát chương trình")
        print("========================================")

        choice = input("Chọn chức năng (1-5): ")

        match choice:
            case "1":
                display_inventory(blood_inventory)

            case "2":
                add_blood_bag(blood_inventory)

            case "3":
                update_expiry(blood_inventory)

            case "4":
                remove_blood_bag(blood_inventory)

            case "5":
                print("Cảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
                break

            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")


main()