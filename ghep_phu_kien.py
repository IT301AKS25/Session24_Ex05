
"""Ghép hai phụ kiện theo ngân sách của FPT Shop: danh mục luôn xếp tăng dần theo (giá, mã)."""


def make_catalog():
    """Có sẵn. Danh mục phụ kiện: list (giá, mã, tên) ĐÃ xếp tăng dần theo (giá, mã)."""
    return [(90000, "FS204", "Dán màn hình"), (150000, "FS201", "Ốp lưng"), (250000, "FS207", "Cáp sạc nhanh"),
            (250000, "FS209", "Giá đỡ điện thoại"), (390000, "FS203", "Củ sạc 20W"), (490000, "FS206", "Chuột không dây"),
            (650000, "FS202", "Sạc dự phòng"), (890000, "FS205", "Tai nghe không dây")]


def money(value):
    """Có sẵn. 890000 -> "890.000đ"."""
    return "{:,}".format(value).replace(",", ".") + "đ"


def check_amount(text):
    """Có sẵn. Số tiền là số nguyên từ 1000 đến 50000000, cho phép dấu chấm ngăn cách; trả int."""
    t = text.strip().replace(".", "")
    if not t.isdigit() or not 1000 <= int(t) <= 50000000:
        raise ValueError("Số tiền phải là số nguyên từ 1000 đến 50000000")
    return int(t)


def exact_pair(catalog, budget):
    """Tìm hai phụ kiện khác nhau có tổng đúng ngân sách bằng hai con trỏ."""
    lo = 0
    hi = len(catalog) - 1
    steps = 0

    # Hai con trỏ tiến về nhau, không ghép một món với chính nó.
    while lo < hi:
        total = catalog[lo][0] + catalog[hi][0]
        steps += 1

        if total == budget:
            return (catalog[lo], catalog[hi]), steps
        elif total < budget:
            lo += 1
        else:
            hi -= 1

    return None, steps


def closest_pair(catalog, budget):
    """Tìm hai phụ kiện có tổng lớn nhất không vượt ngân sách."""
    lo = 0
    hi = len(catalog) - 1
    best_pair = None
    best_total = -1

    while lo < hi:
        total = catalog[lo][0] + catalog[hi][0]

        if total <= budget:
            # Chỉ cập nhật khi tổng tốt hơn để giữ cặp gặp trước nếu bằng nhau.
            if total > best_total:
                best_total = total
                best_pair = (catalog[lo], catalog[hi])

            # Tăng món rẻ hơn để thử tìm tổng lớn hơn.
            lo += 1
        else:
            # Tổng quá lớn, giảm món đắt hơn.
            hi -= 1

    return best_pair


def add_item(catalog, codes, price_text, code, name):
    """Kiểm tra và chèn phụ kiện đúng vị trí theo (giá, mã)."""
    # Kiểm tra giá.
    price = check_amount(price_text)

    # Chuẩn hóa mã và tên.
    code = code.strip().upper()
    name = name.strip()

    # Kiểm tra định dạng mã.
    if (len(code) != 5 or code[:2] != "FS"
            or not code[2:].isascii() or not code[2:].isdigit()):
        raise ValueError("Mã phụ kiện phải có dạng FS và 3 chữ số")

    # Kiểm tra mã trùng.
    if code in codes:
        raise ValueError(f"Mã phụ kiện đã có: {code}")

    # Kiểm tra tên.
    if not 1 <= len(name) <= 40:
        raise ValueError("Tên phụ kiện phải có từ 1 đến 40 ký tự")

    item = (price, code, name)
    key = (price, code)

    # Tìm vị trí chèn bằng tìm kiếm nhị phân.
    left = 0
    right = len(catalog)

    while left < right:
        mid = (left + right) // 2

        if (catalog[mid][0], catalog[mid][1]) < key:
            left = mid + 1
        else:
            right = mid

    # Chèn và cập nhật tập mã.
    catalog.insert(left, item)
    codes.add(code)

    return item, left
