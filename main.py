"""Chương trình menu dòng lệnh kiểm tra tài khoản cảnh báo VietinBank. Chạy: python main.py"""
from danh_sach_den import make_blacklist, build_index, check_transfer, add_to_blacklist, screen_batch, bench

SIZES = (10000, 20000, 40000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETINBANK - CẢNH BÁO TÀI KHOẢN =====")
    print("1. Kiểm tra giao dịch")
    print("2. Thêm tài khoản cảnh báo")
    print("3. Kiểm tra một lô tài khoản")
    print("4. Đo tra cứu list và set")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    # ĐÃ SỬA: menu lặp liên tục; lỗi nhập liệu chỉ kết thúc lượt hiện tại.
    index = build_index(make_blacklist())
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            print("Đã đóng công cụ kiểm tra. Tạm biệt!")
            return

        if choice == "1":
            try:
                account_text = input("Tài khoản nhận: ")
                amount_text = input("Số tiền: ")
                print(check_transfer(index, account_text, amount_text))
            except ValueError as error:
                print(f"Lỗi: {error}")
            except EOFError:
                print("Đã đóng công cụ kiểm tra. Tạm biệt!")
                return
        elif choice == "2":
            try:
                account_text = input("Tài khoản cần thêm: ")
                account = add_to_blacklist(index, account_text)
                print(f"Đã thêm {account}. Danh sách có {len(index)} tài khoản.")
            except ValueError as error:
                print(f"Lỗi: {error}")
            except EOFError:
                print("Đã đóng công cụ kiểm tra. Tạm biệt!")
                return
        elif choice == "3":
            try:
                batch_text = input("Nhập các tài khoản, cách nhau bằng dấu phẩy: ")
                blocked, total, blocked_accounts = screen_batch(index, batch_text)
                details = ", ".join(blocked_accounts) if blocked_accounts else "không có tài khoản nào"
                print(f"Chặn {blocked}/{total}: {details}")
            except ValueError as error:
                print(f"Lỗi: {error}")
            except EOFError:
                print("Đã đóng công cụ kiểm tra. Tạm biệt!")
                return
        elif choice == "4":
            print("n | list (ms) | set (ms)")
            for size, list_ms, set_ms in bench(SIZES):
                print(f"{size} | {list_ms:.2f} | {set_ms:.2f}")
        elif choice == "5":
            print("Đã đóng công cụ kiểm tra. Tạm biệt!")
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
