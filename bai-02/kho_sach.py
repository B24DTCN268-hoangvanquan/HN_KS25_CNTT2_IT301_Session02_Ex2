"""Nghiệp vụ kho sách của nhà sách Fahasa chi nhánh Nguyễn Huệ.

Mỗi đầu sách là một list: [mã sách, tên sách, số cuốn tồn, giá bán (đồng)].
"""

SAMPLE_BOOKS = [
    ["FB001", "Đắc Nhân Tâm", 12, 86000],
    ["FB002", "Nhà Giả Kim", 25, 79000],
    ["FB003", "Tuổi Trẻ Đáng Giá Bao Nhiêu", 8, 90000],
    ["FB004", "Cây Cam Ngọt Của Tôi", 25, 108000],
    ["FB005", "Mắt Biếc", 4, 110000],
]


def make_books():
    """Có sẵn. Trả về bản sao kho sách mẫu."""
    return [book[:] for book in SAMPLE_BOOKS]


def money(amount):
    """Có sẵn. 1250000 -> "1.250.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def format_book(book):
    """Có sẵn. "FB001 | Đắc Nhân Tâm | tồn 12 | 86.000đ"."""
    return f"{book[0]} | {book[1]} | tồn {book[2]} | {money(book[3])}"


def parse_positive(text, message):
    """Có sẵn. Đổi chuỗi thành số nguyên dương; sai (rỗng, chữ, số thực, 0, âm) báo ValueError(message)."""
    text = text.strip()
    if not text.isdigit() or int(text) == 0:
        raise ValueError(message)
    return int(text)


def stock_summary(books):
    """Trả về bộ (số đầu sách, tổng số cuốn tồn, tổng giá trị tồn = tổng số cuốn × giá của từng đầu sách)."""
    tong_cuon = 0
    tong_tri_gia = 0
    for sach in books:
        tong_cuon += sach[2]
        tong_tri_gia += sach[2] * sach[3]
    return len(books), tong_cuon, tong_tri_gia


def find_book(books, code):
    """Đầu sách có mã code (không phân biệt hoa thường, bỏ khoảng trắng hai đầu) hoặc None."""
    ma_tim = str(code).strip().upper()
    for sach in books:
        if str(sach[0]).strip().upper() == ma_tim:
            return sach
    return None


def add_stock(book, qty_text):
    """Cộng thêm số cuốn vào đầu sách đã có, trả về số tồn mới.
    Số lượng sai báo ValueError("Số lượng phải là số nguyên dương")."""
    so_them = parse_positive(str(qty_text), "Số lượng phải là số nguyên dương")
    book[2] = book[2] + so_them
    return book[2]


def add_book(books, code, title, price_text, qty_text):
    """Thêm đầu sách mới vào cuối kho, trả về đầu sách mới. Lỗi (kho giữ nguyên):
    "Mã sách không được để trống", "Mã sách <MÃ> đã có trong kho", "Tên sách không được để trống",
    "Giá bán phải là số nguyên dương", "Số lượng phải là số nguyên dương"."""
    ma_moi = str(code).strip().upper()
    if ma_moi == "":
        raise ValueError("Mã sách không được để trống")

    if find_book(books, ma_moi) is not None:
        raise ValueError(f"Mã sách {ma_moi} đã có trong kho")

    ten_sach = str(title).strip()
    if ten_sach == "":
        raise ValueError("Tên sách không được để trống")

    gia_ban = parse_positive(str(price_text), "Giá bán phải là số nguyên dương")
    so_luong = parse_positive(str(qty_text), "Số lượng phải là số nguyên dương")

    sach_moi = [ma_moi, ten_sach, so_luong, gia_ban]
    books.append(sach_moi)
    return sach_moi


def sell_book(books, code, qty_text):
    """Bán qty cuốn, trả về đầu sách sau khi bán. Lỗi (kho giữ nguyên): "Mã sách <MÃ> không có trong kho",
    "Số lượng phải là số nguyên dương", "Không đủ sách: còn <n> cuốn"."""
    ma_ban = str(code).strip().upper()
    sach = find_book(books, ma_ban)
    if sach is None:
        raise ValueError(f"Mã sách {ma_ban} không có trong kho")

    so_ban = parse_positive(str(qty_text), "Số lượng phải là số nguyên dương")
    if so_ban > sach[2]:
        raise ValueError(f"Không đủ sách: còn {sach[2]} cuốn")

    sach[2] -= so_ban
    return sach


def top_stock(books, k):
    """List k đầu sách tồn nhiều nhất, nhiều trước; bằng nhau thì giữ thứ tự trong kho; không làm đổi thứ tự của books."""
    if k <= 0 or not books:
        return []
    ds_sap_xep = sorted(books, key=lambda b: b[2], reverse=True)
    return ds_sap_xep[:k]