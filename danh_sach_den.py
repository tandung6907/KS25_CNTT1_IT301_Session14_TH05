"""Kiểm tra tài khoản nhận tiền với danh sách cảnh báo lừa đảo của VietinBank."""
import timeit


def make_blacklist():
    """Có sẵn. Danh sách tài khoản cảnh báo mẫu (có số viết kèm dấu cách, dấu gạch)."""
    return ["1903 5566 7788", "0071000123456", "108-869-123-456", "19035566778899", "123456789", "9704 1234 5678"]


def money(amount):
    """Có sẵn. Số tiền có dấu chấm ngăn cách hàng nghìn."""
    return f"{amount:,}".replace(",", ".")


def normalize_account(text):
    """Bỏ dấu cách, dấu gạch; hợp lệ khi gồm 9 đến 14 chữ số."""
    # ĐÃ SỬA: chuẩn hóa định dạng rồi kiểm tra độ dài và ký tự.
    if not isinstance(text, str):
        raise ValueError("Số tài khoản phải gồm 9 đến 14 chữ số")
    account = text.replace(" ", "").replace("-", "")
    if not 9 <= len(account) <= 14 or not all("0" <= digit <= "9" for digit in account):
        raise ValueError("Số tài khoản phải gồm 9 đến 14 chữ số")
    return account


def build_index(accounts):
    """Set các số tài khoản đã chuẩn hóa (tạo một lần, tra nhiều lần)."""
    # ĐÃ SỬA: chuẩn hóa một lần và tạo chỉ mục set để tra cứu nhanh.
    return {normalize_account(account) for account in accounts}


def check_transfer(index, account_text, amount_text):
    """Dòng kết quả kiểm tra một giao dịch."""
    # ĐÃ SỬA: kiểm tra tài khoản và tiền trước khi tạo thông báo.
    account = normalize_account(account_text)
    try:
        amount_digits = amount_text.strip()
        if not amount_digits or not all("0" <= digit <= "9" for digit in amount_digits):
            raise ValueError
        amount_value = int(amount_digits)
    except (AttributeError, ValueError):
        raise ValueError("Số tiền phải là số nguyên từ 10000 trở lên")
    if amount_value < 10000:
        raise ValueError("Số tiền phải là số nguyên từ 10000 trở lên")
    if account in index:
        return f"CHẶN: tài khoản {account} nằm trong danh sách cảnh báo"
    return f"Cho phép chuyển {money(amount_value)}đ tới {account}"


def add_to_blacklist(index, account_text):
    """Thêm tài khoản cảnh báo; trả số đã chuẩn hóa."""
    # ĐÃ SỬA: set phát hiện trùng sau chuẩn hóa.
    account = normalize_account(account_text)
    if account in index:
        raise ValueError("Tài khoản đã có trong danh sách cảnh báo")
    index.add(account)
    return account


def screen_batch(index, batch_text):
    """Kiểm tra một lô số tài khoản cách nhau dấu phẩy; trả (số bị chặn, tổng số, list số bị chặn theo thứ tự)."""
    # ĐÃ SỬA: xử lý từng số theo thứ tự nhập, truy vấn trực tiếp trên set.
    accounts = [normalize_account(item) for item in batch_text.split(",")]
    blocked_accounts = [account for account in accounts if account in index]
    return len(blocked_accounts), len(accounts), blocked_accounts


def bench(sizes, queries=2000):
    """Mỗi n: (n, ms tra queries lần bằng `in` trên list, ms tra bằng `in` trên set). Dữ liệu dựng ngoài phần tính giờ."""
    # ĐÃ SỬA: dựng dữ liệu ngoài vùng đo và chỉ tính thời gian phép tra `in`.
    results = []
    for size in sizes:
        accounts = [str(100000000 + i) for i in range(size)]
        account_set = set(accounts)
        query_accounts = [str(900000000 + i) for i in range(queries)]
        list_globals = {"accounts": accounts, "query_accounts": query_accounts}
        set_globals = {"account_set": account_set, "query_accounts": query_accounts}
        list_seconds = timeit.timeit(
            "sum(account in accounts for account in query_accounts)",
            globals=list_globals,
            number=1,
        )
        set_seconds = timeit.timeit(
            "sum(account in account_set for account in query_accounts)",
            globals=set_globals,
            number=1,
        )
        results.append((size, list_seconds * 1000, set_seconds * 1000))
    return results
