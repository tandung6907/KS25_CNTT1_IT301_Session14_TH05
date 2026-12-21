# Phân tích và thiết kế: tài khoản cảnh báo VietinBank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Kiểm tra giao dịch | Số tài khoản và tiền (chuỗi) | Báo CHẶN nếu có trong danh sách; nếu không, báo Cho phép chuyển với tiền có dấu phân cách hàng nghìn. | Bỏ dấu cách, dấu gạch; số tài khoản sai: `Lỗi: Số tài khoản phải gồm 9 đến 14 chữ số`. Tiền không phải số nguyên hoặc nhỏ hơn 10.000: `Lỗi: Số tiền phải là số nguyên từ 10000 trở lên`. |
| Thêm tài khoản cảnh báo | Số tài khoản (chuỗi) | Thêm số đã chuẩn hóa và báo số lượng tài khoản hiện có. | Chuẩn hóa như trên; số đã có (kể cả viết kiểu khác): `Lỗi: Tài khoản đã có trong danh sách cảnh báo`. |
| Kiểm tra một lô | Các số tài khoản, cách nhau bằng dấu phẩy | Báo số bị chặn/tổng số và liệt kê số bị chặn theo thứ tự nhập. | Mỗi số được chuẩn hóa; một số sai làm lượt kiểm tra báo lỗi tài khoản. |
| Đo tra cứu | Không nhập; n = 10.000, 20.000, 40.000; 2.000 lượt tra mỗi cỡ | Bảng thời gian `in` trên list và set (ms). | Dựng dữ liệu trước khi đo; các truy vấn đo không có trong danh sách. |
| Thoát / lựa chọn menu | Số từ 1 đến 5 | Thoát với lời chào; chức năng tương ứng với lựa chọn hợp lệ. | Lựa chọn ngoài 1-5: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

Tạo set từ danh sách mẫu sau khi chuẩn hóa. Lặp menu đến khi chọn Thoát. Mỗi chức năng nhận dữ liệu, chuẩn hóa và kiểm tra; lỗi được báo trong lượt hiện tại, không dừng chương trình. Kiểm tra giao dịch và lô tra cứu trực tiếp trên set; thao tác thêm cũng dùng set để phát hiện trùng.

## 3. Số đo trên máy của bạn

Python 3.14.6; 2.000 truy vấn không khớp, dữ liệu dựng ngoài phần tính giờ.

| n | list (ms) | set (ms) | Tỉ lệ khi n gấp đôi |
|---|---|---|---|
| 10.000 | 210.04 | 0.30 | — |
| 20.000 | 409.80 | 0.33 | list 1,95x; set 1,09x |
| 40.000 | 922.60 | 0.36 | list 2,25x; set 1,11x |

## 4. Big-O của in trên list và set

`x in list`: O(n) mỗi lần; q lượt tra: O(qn).  
`x in set`: trung bình O(1) mỗi lần (xấu nhất O(n)); q lượt tra: trung bình O(q).  
Nếu tính cả bước tạo set ban đầu: O(n + q) trung bình.

## 5. Kết luận gửi ban quản lý

Khi n tăng gấp đôi, thời gian tra list tăng xấp xỉ gấp đôi; set gần như không đổi. Với 40.000 tài khoản, đo được list 922,60 ms so với set 0,36 ms cho 2.000 lượt. Nên dùng set để kiểm tra giao dịch thường xuyên; cần chuẩn hóa tài khoản trước khi tra cứu.
