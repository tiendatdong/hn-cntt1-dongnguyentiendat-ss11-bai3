# PHÂN TÍCH - SAPO PRINT TEMPLATE CLI

## 1. Phân tích Input/Output

### Chức năng 1: Xem các mẫu in

- Input: Không có.
- Output: Danh sách mẫu in hiện tại, đánh số từ 1.
- Trường hợp thường: Hiển thị toàn bộ mẫu.

### Chức năng 2: Thêm mẫu in

- Input: Nội dung mẫu in.
- Output: Thông báo thêm thành công và số thứ tự mẫu.
- Nếu mẫu hợp lệ: Thêm vào danh sách.
- Nếu mẫu sai ngoặc: Báo lỗi và vị trí.
- Nếu mẫu rỗng hoặc dài hơn 200 ký tự: Báo lỗi dữ liệu.

### Chức năng 3: Kiểm tra một mẫu

- Input: Mẫu in và cách kiểm tra.
- Lựa chọn 1: Chỉ báo Hợp lệ hoặc Không hợp lệ.
- Lựa chọn 2: Hiển thị chi tiết lỗi hoặc Hợp lệ.
- Menu phụ sai: Báo Lựa chọn không hợp lệ.

### Chức năng 4: Thoát

- Input: Lựa chọn 4.
- Output: Đã lưu các mẫu in. Tạm biệt!

## 2. Thiết kế LinkedStack

Sử dụng danh sách liên kết đơn.

- Node lưu giá trị và liên kết đến node tiếp theo.
- head là đỉnh ngăn xếp.
- \_size lưu số phần tử.

Mỗi phần tử ngăn xếp chứa:
(ký tự ngoặc mở, vị trí)

Các phương thức:

- push(): Thêm phần tử vào head.
- pop(): Lấy phần tử tại head.
- peek(): Xem phần tử tại head.
- is_empty(): Kiểm tra ngăn xếp rỗng.
- size(): Trả về số phần tử.

## 3. Luồng chương trình

1. Khởi tạo danh sách mẫu bằng make_templates().
2. Hiển thị menu chính.
3. Nhận lựa chọn người dùng.
4. Nếu chọn xem: Hiển thị danh sách mẫu.
5. Nếu chọn thêm: Làm sạch dữ liệu, kiểm tra ngoặc rồi mới thêm.
6. Nếu chọn kiểm tra: Hiển thị menu phụ và kiểm tra mẫu.
7. Nếu chọn thoát: Kết thúc chương trình.
8. Nếu nhập sai: Thông báo lỗi và quay lại menu.

## 4. Chạy tay check_template

### Trường hợp 1: Giảm (10%]

Đánh số ký tự:

- Dấu '(' ở vị trí 6.
- Dấu ']' ở vị trí 10.

Diễn biến ngăn xếp:

| Ký tự | Vị trí | Ngăn xếp   |
| ----- | -----: | ---------- |
| (     |      6 | [('(', 6)] |
| ]     |     10 | [('(', 6)] |

Tại vị trí 10, dấu ] không khớp với dấu ( đang ở đỉnh.

Kết quả:
Vị trí 10: dấu ']' không khớp với '(' ở vị trí 6

### Trường hợp 2: ([)]

Diễn biến ngăn xếp:

| Ký tự | Vị trí | Ngăn xếp                        |
| ----- | -----: | ------------------------------- |
| (     |      1 | [('(', 1)]                      |
| [     |      2 | [('(', 1), ('[', 2)]            |
| )     |      3 | Không thay đổi vì phát hiện lỗi |

Tại vị trí 3, dấu ) không khớp với dấu [ ở đỉnh.

Kết quả:
Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2

## 5. Xử lý các trường hợp biên

### Bẫy 1: Đúng số lượng, sai thứ tự

- Ví dụ: ([)]
- Dùng ngăn xếp để kiểm tra đúng cặp ngoặc.
- Báo lỗi tại vị trí 3.

### Bẫy 2: Ngoặc trong nháy kép

- Ví dụ: "{" "}"
- Bỏ qua toàn bộ ký tự nằm trong nháy kép.
- Nếu nháy kép chưa đóng, báo vị trí dấu nháy mở.

### Bẫy 3: Lỗi đầu tiên

- Ví dụ: a)(
- Phát hiện dấu ) không có dấu mở tại vị trí 2.
- Không tiếp tục xét dấu ( phía sau.

### Bẫy 4: Còn nhiều ngoặc mở

- Ví dụ: {[(
- Lấy phần tử trên đỉnh ngăn xếp.
- Báo dấu ( tại vị trí 3 chưa được đóng.

### Bẫy 5: Nhập sai

- Mẫu rỗng: Báo lỗi độ dài.
- Mẫu dài hơn 200 ký tự: Báo lỗi độ dài.
- Menu chính sai: Báo lựa chọn không hợp lệ.
- Menu phụ sai: Báo lựa chọn không hợp lệ.

## 6. Phân tích độ phức tạp

Gọi n là độ dài mẫu in.

Thời gian:

- Duyệt mẫu: O(n).
- push(): O(1).
- pop(): O(1).
- peek(): O(1).
- is_empty(): O(1).
- size(): O(1).

Tổng thời gian kiểm tra: O(n).

Bộ nhớ:

- Ngăn xếp lưu các dấu ngoặc mở chưa được đóng.
- Trường hợp nhiều nhất là mẫu chứa toàn dấu ngoặc mở.
- Bộ nhớ ngăn xếp tối đa O(n).

## 7. Vì sao chỉ đếm số ngoặc không đủ?

Phương pháp đếm chỉ xác định được số lượng ngoặc mở và đóng.

Ví dụ: ([)]

Số lượng ngoặc mở và đóng bằng nhau nhưng thứ tự đóng sai.

LinkedStack giúp ghi nhớ thứ tự các dấu ngoặc mở. Khi gặp dấu đóng, chương trình so sánh với dấu mở gần nhất.

Nhờ đó phát hiện được sai cặp, sai thứ tự và xác định chính xác vị trí lỗi.
