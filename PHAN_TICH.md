
# Phân tích và thiết kế: ghép phụ kiện theo ngân sách FPT Shop

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp lỗi / bẫy |
|---|---|---|---|
| 1. Xem danh mục | Không | Danh sách tăng theo giá, mã; tổng số phụ kiện | Danh mục rỗng: Có 0 phụ kiện |
| 2. Ghép đúng | Ngân sách 1.000–50.000.000 | Cặp đúng tổng và số bước | Không có cặp: thông báo không tìm thấy; 180.000đ không ghép một món với chính nó |
| 3. Ghép sát nhất | Ngân sách | Cặp có tổng lớn nhất không vượt ngân sách, tiền dư | Không đủ mua hai món: danh mục rỗng, một món hoặc ngân sách quá nhỏ |
| 4. Thêm phụ kiện | Giá, mã FSxxx, tên | Thêm đúng vị trí, cập nhật tập mã | Giá sai, mã sai, mã trùng, tên sai: in Lỗi |
| 5. Thoát | Lựa chọn 5 | Thông báo số phụ kiện hiện tại và tạm biệt | Không có |

**Bẫy cần chú ý:**
- Hai món cùng giá vẫn có thể ghép nếu là hai phụ kiện khác nhau.
- FS208 giá 250.000đ phải đứng giữa FS207 và FS209.
- Dữ liệu sai không được làm thay đổi danh mục.
- Số bước là số lần tính tổng hai con trỏ.

## 2. Luồng chương trình

1. Khởi tạo danh mục bằng `make_catalog()`.
2. Tạo tập `codes` chứa các mã phụ kiện.
3. Hiển thị menu và nhận lựa chọn.
4. Xử lý:
   - Chọn 1: duyệt và in danh mục.
   - Chọn 2: kiểm tra ngân sách, gọi `exact_pair()`.
   - Chọn 3: kiểm tra ngân sách, gọi `closest_pair()`.
   - Chọn 4: kiểm tra dữ liệu, tìm vị trí và chèn phụ kiện.
   - Chọn 5: in lời tạm biệt và kết thúc.
5. Nếu dữ liệu sai, in `Lỗi: ...` và quay lại menu.

## 3. Các bước và lưu đồ của exact_pair

**Thuật toán:**

- B1: Đặt `lo = 0`, `hi = len(catalog) - 1`, `steps = 0`.
- B2: Khi `lo < hi`, tính tổng giá hai món.
- B3: Tăng `steps` lên 1.
- B4: Nếu tổng bằng ngân sách, trả về cặp và số bước.
- B5: Nếu tổng nhỏ hơn ngân sách, tăng `lo`.
- B6: Nếu tổng lớn hơn ngân sách, giảm `hi`.
- B7: Nếu hai con trỏ gặp nhau, trả về `None` và số bước.

**Lưu đồ:**

```text
       Bắt đầu
           |
    lo = 0, hi = n-1
           |
        lo < hi?
       /        \
     Sai         Đúng
      |            |
  Trả None     Tính tổng
                 |
             Tăng steps
                 |
          Tổng == budget?
           /          \
         Có            Không
         |               |
      Trả cặp       Tổng < budget?
                    /         \
                  Có           Không
                   |              |
                lo += 1        hi -= 1
                   \              /
                    Quay lại lo < hi
```

### Chạy tay ngân sách 800.000đ

| Bước | lo | hi | Tổng | So với ngân sách | Dịch |
|---|---|---|---:|---|---|
| 1 | FS204 (90k) | FS205 (890k) | 980k | Lớn hơn | hi-- |
| 2 | FS204 (90k) | FS202 (650k) | 740k | Nhỏ hơn | lo++ |
| 3 | FS201 (150k) | FS202 (650k) | 800k | Bằng | Trả cặp |

Kết quả: FS201 + FS202, 3 bước.

### Chạy tay ngân sách 180.000đ

| Bước | lo | hi | Tổng | So với ngân sách | Dịch |
|---|---|---|---:|---|---|
| 1 | 90k | 890k | 980k | Lớn hơn | hi-- |
| 2 | 90k | 650k | 740k | Lớn hơn | hi-- |
| 3 | 90k | 490k | 580k | Lớn hơn | hi-- |
| 4 | 90k | 390k | 480k | Lớn hơn | hi-- |
| 5 | 90k | 250k | 340k | Lớn hơn | hi-- |
| 6 | 90k | 250k | 340k | Lớn hơn | hi-- |
| 7 | 90k | 150k | 240k | Lớn hơn | hi-- |

Kết quả: Không có cặp, 7 bước.

## 4. Vì sao bỏ được một món?

Danh mục đã được sắp xếp tăng dần theo giá.

- Nếu tổng nhỏ hơn ngân sách: bỏ món ở `lo` vì ghép nó với bất kỳ món nào còn lại ở bên phải cũng không thể tạo tổng lớn hơn tổng hiện tại.
- Nếu tổng lớn hơn ngân sách: bỏ món ở `hi` vì ghép nó với bất kỳ món nào còn lại ở bên trái cũng vẫn vượt ngân sách.

Điều kiện quan trọng: danh mục phải được sắp xếp tăng dần theo giá. Hai con trỏ dựa vào tính chất này để loại bỏ các khả năng không cần xét.

## 5. Thiết kế closest_pair

**Cách thực hiện:**

1. Khởi tạo `lo`, `hi`, `best_pair = None`, `best_total = -1`.
2. Trong khi `lo < hi`, tính tổng hai món.
3. Nếu tổng không vượt ngân sách:
   - Nếu tổng lớn hơn kỷ lục, cập nhật `best_total` và `best_pair`.
   - Tăng `lo` để thử tìm tổng lớn hơn.
4. Nếu tổng vượt ngân sách, giảm `hi`.
5. Kết thúc, trả về cặp tốt nhất hoặc `None`.

Chỉ cập nhật khi tổng lớn hơn kỷ lục để giữ cặp gặp trước nếu có nhiều cặp cùng tổng.

### Chạy tay ngân sách 1.000.000đ

| lo | hi | Tổng | Xử lý |
|---|---|---:|---|
| 90k | 890k | 980k | Ghi kỷ lục, lo++ |
| 150k | 890k | 1.040k | Vượt, hi-- |
| 150k | 650k | 800k | lo++ |
| 250k | 650k | 900k | lo++ |
| 250k | 650k | 900k | lo++ |
| 390k | 650k | 1.040k | Vượt, hi-- |
| 390k | 490k | 880k | lo++ |
| 490k | 490k | Dừng | Hai con trỏ không còn thỏa lo < hi |

Kết quả: FS204 + FS205 = 980.000đ, còn dư 20.000đ.

## 6. Big-O

| Chức năng | Độ phức tạp | Giải thích |
|---|---|---|
| exact_pair | O(n) | Hai con trỏ, mỗi bước dịch một con trỏ |
| closest_pair | O(n) | Hai con trỏ, duyệt tối đa n-1 lần |
| Tìm vị trí thêm | O(log n) | Tìm kiếm nhị phân |
| Chèn phụ kiện | O(n) | insert() phải dịch chuyển phần tử |
| Thử mọi cặp | O(n²) | Hai vòng lặp lồng nhau |

**Kết luận:** Hai hàm ghép sử dụng O(n), bộ nhớ phụ O(1), phù hợp với danh mục 300.000 phụ kiện. So với cách thử mọi cặp O(n²), thuật toán hai con trỏ tiết kiệm thời gian đáng kể.
