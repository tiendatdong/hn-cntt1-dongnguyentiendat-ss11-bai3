
from mau_in import make_templates, add_template, check_template


def show_menu():
    print("===== SAPO - MẪU IN HÓA ĐƠN =====")
    print("1. Xem các mẫu in")
    print("2. Thêm mẫu in")
    print("3. Kiểm tra một mẫu")
    print("4. Thoát")


def show_templates(templates):
    for index, template in enumerate(templates, start=1):
        print(f"{index}. {template}")


def check_menu():
    print("1. Chỉ báo đúng/sai  2. Chi tiết lỗi")
    choice = input("Chọn cách kiểm tra: ").strip()

    if choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return

    text = input("Mẫu in: ")
    error = check_template(text)

    if choice == "1":
        if error is None:
            print("Hợp lệ")
        else:
            print("Không hợp lệ")
    else:
        if error is None:
            print("Hợp lệ")
        else:
            print(error)


def main():
    templates = make_templates()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            show_templates(templates)

        elif choice == "2":
            text = input("Mẫu in: ")

            try:
                add_template(templates, text)
                print(f"Đã thêm mẫu {len(templates)}.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            check_menu()

        elif choice == "4":
            print("Đã lưu các mẫu in. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
