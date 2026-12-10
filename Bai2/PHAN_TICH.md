# Phân tích và thiết kế: tiết kiệm tích lũy Techcombank

## 1. Input / Output

| Chức năng                     | Dữ liệu nhập (kiểu)                 | Kết quả in ra khi hợp lệ              | Thông báo trong các bẫy                     |
| ------------------------------- | --------------------------------------- | ----------------------------------------- | ----------------------------------------------- |
| Nhập tiền gửi và lãi xuất | tiền gửi: int, lãi suất : số thực | lưu thông tin tiền gửi và lãi xuất | tiền gửi, lãi suất không hợp lệ          |
| số dư sau n tháng            | số nguyên từ 0-600                   | số dư sau n tháng                      | số tháng từ 0-600                            |
| sô tháng đạt mục tiêu     | số tiền mực tiêu                    | số tháng cần đạt mục tiêu          | số dư khoogn tăng hoặc cần hơn 600 tháng |
| Bảng số dư cuối mỗi năm   | số nguyên từ 1-50                    | danh sách số dư cuối mỗi năm        | số năm từ 1-50                               |
| Thoát                          | không                                  | kết thúc                                | lựa chọn không hợp lệ                      |

## 2. Luồng chương trình

1. Hiển thị menu chức năng.
2. Người dùng nhập tiền gửi và lãi suất.
3. Chọn chức năng tính toán từ 2–4.
4. Kiểm tra dữ liệu đầu vào và thực hiện tính toán.
5. Nếu chọn 5 thì kết thúc chương trình, nếu không tiếp tục hiển thị menu.

## 3. Ba hàm đệ quy

| Hàm            | Trường hợp cơ sở                          | Bước đệ quy                                           | Vì sao dừng                                       |
| --------------- | ---------------------------------------------- | --------------------------------------------------------- | --------------------------------------------------- |
| balance_after   | months == 0 trả về số dư                   | tính lãi rồi gọi lại với month-1                    | số tháng giảm về 0                              |
| months_to_reach | Số dư >= mục tiêu thì trả về số tháng | Cộng lãi vào gốc, tăng số tháng lên 1             | Đạt mục tiêu hoặc chạm giới hạn 600 tháng. |
| yearly_table    | years == 0 trả về []                         | Tính số dư sau 12 tháng rồi gọi lại với years - 1 | Số năm giảm về 0.                               |

## 4. Độ sâu đệ quy và giới hạn 600 tháng

* balance_after: Độ sâu tối đa 600 lần gọi.
* months_to_reach: Giới hạn tối đa 600 tháng.
* yearly_table: Độ sâu bằng số năm cần tính.
* Giới hạn 600 tháng giúp tránh đệ quy quá sâu và ngăn chương trình tính toán vô hạn khi không thể đạt mục tiêu.
