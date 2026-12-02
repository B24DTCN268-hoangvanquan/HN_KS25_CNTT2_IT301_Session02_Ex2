# Phân tích và thiết kế: kho sách Fahasa

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Danh sách kho `books` (`list`) | Từng dòng đánh số `<stt>. <mã> \| <tên> \| tồn <sl> \| <giá>`, cuối dòng `Tổng: <a> đầu sách, <b> cuốn, trị giá <c>` | Kho rỗng in `Kho sách đang trống.` |
| 2 | Mã sách (`str`), nếu đã có thì nhập số lượng thêm (`str`), nếu mới thì nhập tên, giá, số lượng (`str`) | Mã cũ: `Đã cộng thêm sách. Tồn mới: <n>.`; Mã mới: `Đã thêm sách mới <mã>. Kho có <n> đầu sách.` | `Lỗi: Mã sách không được để trống`, `Lỗi: Mã sách <MÃ> đã có trong kho`, `Lỗi: Tên sách không được để trống`, `Lỗi: Giá bán phải là số nguyên dương`, `Lỗi: Số lượng phải là số nguyên dương` |
| 3 | Mã sách (`str`), số lượng bán (`str`) | `Đã bán. <tên sách> còn <n> cuốn.` | `Lỗi: Mã sách <MÃ> không có trong kho`, `Lỗi: Số lượng phải là số nguyên dương`, `Lỗi: Không đủ sách: còn <n> cuốn` |
| 4 | Không cần nhập thêm (lấy top 3 từ `books`) | `Top 3 sách tồn nhiều nhất:` và các dòng đánh số 1..3 | Kho rỗng in `Kho sách đang trống.` |
| Menu | Phím chọn (`str`) | Chạy chức năng 1-4; chọn `5` in `Đã đóng sổ kho. Hẹn gặp lại!` và thoát | Nhập sai (`x`, `0`, `9`, Enter trống...): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

- Khởi tạo danh sách `books = make_orders()` (thực tế là `make_books()`).
- Vào vòng lặp `while True`, gọi `show_menu()` và đọc lựa chọn.
- Nếu chọn `1..4` thì gọi hàm xử lý tương ứng; nếu `5` thì in thông báo đóng sổ và thoát; khác thì báo lựa chọn không hợp lệ.

## 3. Top 3 và thứ tự của kho; bộ nhớ phụ

- Không sắp xếp trực tiếp trên `books` vì `books` đang lưu thứ tự các đầu sách trong kho; nếu đổi chỗ trên `books` thì lần xem danh sách (chức năng 1) sau đó sẽ bị lệch thứ tự.
- Dùng `sorted(books, key=lambda b: b[2], reverse=True)[:k]` tạo một danh sách mới chứa tham chiếu tới các phần tử, nên tốn thêm khoảng $O(n)$ bộ nhớ phụ cho mảng tạm lúc sắp xếp (rồi cắt lấy tối đa `k` phần tử).

## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
| 1. Xem kho sách | O(n) | Duyệt qua n đầu sách để in và tính tổng tồn, trị giá |
| 2. Nhập sách | O(n) | Tìm mã sách trong kho mất tối đa n bước |
| 3. Bán sách | O(n) | Tìm mã sách trong kho rồi trừ tồn |
| 4. Top 3 sách tồn nhiều nhất | O(n log n) | Dùng `sorted()` trên danh sách n đầu sách |