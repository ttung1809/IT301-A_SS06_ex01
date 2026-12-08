Dưới đây là bài làm tham khảo. Bạn giữ nguyên `kiem_tra.py` của thư mục khởi đầu, chỉ thay `don_thuoc.py`, `main.py` và thêm `PHAN_TICH.md`.

---

## 1. `PHAN_TICH.md`

```markdown
# PHÂN TÍCH & THIẾT KẾ

## 1. Cấu trúc dữ liệu

Danh sách đơn là `list`, mỗi đơn là `list` gồm 3 phần tử:

```text
[mã_đơn, trạng_thái, số_tiền]
```

Trong đó:

- `mã_đơn`: chuỗi dạng `PC` + 4 chữ số, ví dụ `PC1005`.
- `trạng_thái`: `"MOI"` hoặc `"HUY"`.
- `số_tiền`: số nguyên dương.

Danh sách được giữ theo thứ tự nhận đơn.

---

## 2. Input/Output từng chức năng

### Chức năng 1 — Xem danh sách đơn

- Input: `orders`.
- Output: in danh sách đơn ra màn hình.
- Trường hợp thường: in đủ mã, trạng thái, số tiền.
- Danh sách rỗng: không báo lỗi, chỉ thông báo danh sách trống hoặc in tiêu đề.

### Chức năng 2 — Nhận đơn

- Input: mã đơn, số tiền.
- Output:
  - Nếu hợp lệ: thêm `[mã, "MOI", số_tiền]` vào cuối danh sách.
  - Nếu mã sai dạng: thông báo `Mã đơn không hợp lệ.`
  - Nếu số tiền không phải số nguyên dương: thông báo `Số tiền không hợp lệ.`
- Không dừng chương trình khi nhập sai.

### Chức năng 3 — Hủy đơn

- Input: mã đơn.
- Output:
  - Mọi đơn có mã tương ứng và đang `"MOI"` chuyển thành `"HUY"`.
  - In `Đã hủy <k> đơn.`
  - Nếu không có đơn `"MOI"` nào để hủy: thông báo không tìm thấy.
- Mã sai dạng: `Mã đơn không hợp lệ.`

### Chức năng 4 — Dọn danh sách

Menu phụ:

```text
1. Bỏ đơn hủy  2. Gộp đơn trùng liền nhau  3. Đảo thứ tự
```

#### 4.1. Bỏ đơn hủy

- Input: `orders`.
- Output: danh sách bị sửa tại chỗ, trả về số đơn đã bỏ.
- Thông báo: `Đã bỏ <k> đơn hủy. Còn <n> đơn.`
- Giữ nguyên thứ tự các đơn còn lại.

#### 4.2. Gộp đơn trùng liền nhau

- Input: `orders`.
- Output: danh sách bị sửa tại chỗ, trả về số đơn bị gộp.
- Giữ đơn đầu tiên trong mỗi nhóm trùng liên tiếp.
- Chỉ gộp khi trùng liền nhau: `A, B, A` thì không gộp.
- Thông báo: `Đã gộp <k> đơn trùng. Còn <n> đơn.`

#### 4.3. Đảo thứ tự

- Input: `orders`.
- Output: đảo danh sách tại chỗ bằng hai chỉ số.
- Không dùng `reverse()`, `[::-1]`, `reversed()`.
- Thông báo: `Đã đảo thứ tự danh sách.`

### Chức năng 5 — Thoát

- Kết thúc chương trình.

---

## 3. Chạy tay `compact` trên 9 đơn mẫu

Danh sách ban đầu theo mã đơn:

```text
[PC1001, PC1002, PC1003, PC1003, PC1003, PC1004, PC1005, PC1005, PC1006]
```

Trong đó `PC1002`, `PC1004` là `HUY`; các đơn còn lại là `MOI`.

`compact` dồn các đơn `MOI` lên đầu, giữ thứ tự, đếm số lần gán.

| Bước | read | write | Hành động | Danh sách sau bước | Tổng gán |
|---:|---:|---:|---|---|---:|
| 0 | - | 0 | Khởi tạo | PC1001, PC1002, PC1003, PC1003, PC1003, PC1004, PC1005, PC1005, PC1006 | 0 |
| 1 | 0 | 0 | PC1001 là MOI, write == read, không gán; write = 1 | không đổi | 0 |
| 2 | 1 | 1 | PC1002 là HUY, bỏ qua | không đổi | 0 |
| 3 | 2 | 1 | PC1003 là MOI, gán `orders[1] = orders[2]`; write = 2 | PC1001, PC1003, PC1003, PC1003, PC1003, PC1004, PC1005, PC1005, PC1006 | 1 |
| 4 | 3 | 2 | PC1003 là MOI, gán `orders[2] = orders[3]`; write = 3 | không đổi | 2 |
| 5 | 4 | 3 | PC1003 là MOI, gán `orders[3] = orders[4]`; write = 4 | không đổi | 3 |
| 6 | 5 | 4 | PC1004 là HUY, bỏ qua | không đổi | 3 |
| 7 | 6 | 4 | PC1005 là MOI, gán `orders[4] = orders[6]`; write = 5 | PC1001, PC1003, PC1003, PC1003, PC1005, PC1004, PC1005, PC1005, PC1006 | 4 |
| 8 | 7 | 5 | PC1005 là MOI, gán `orders[5] = orders[7]`; write = 6 | PC1001, PC1003, PC1003, PC1003, PC1005, PC1005, PC1005, PC1005, PC1006 | 5 |
| 9 | 8 | 6 | PC1006 là MOI, gán `orders[6] = orders[8]`; write = 7 | PC1001, PC1003, PC1003, PC1003, PC1005, PC1005, PC1006, PC1005, PC1006 | 6 |

Kết thúc: `write = 7`, số lần gán là `6`. Phần hợp lệ đầu danh sách gồm 7 đơn `MOI`. Hậu tố từ vị trí 7 trở đi không còn ý nghĩa; `drop_cancelled` sẽ `del orders[write:]`.

---

## 4. So sánh `remove` trong vòng lặp và dồn tại chỗ

### Cách cũ: `remove` trong vòng lặp

Mỗi lần `remove` một phần tử ở vị trí `i`, Python phải dịch toàn bộ phần tử phía sau sang trái một vị trí.

Ví dụ xóa đơn ở đầu danh sách có `n` phần tử thì phải dịch `n - 1` phần tử. Nếu xóa `m` đơn, tổng số lần dịch có thể xấp xỉ:

```text
(n - 1) + (n - 2) + ... 
```

Trường hợp xấu nhất `m ≈ n`:

```text
O(n²)
```

### Cách mới: dồn tại chỗ

`drop_cancelled` chỉ duyệt danh sách một lần:

- `read` đọc từng đơn.
- `write` ghi các đơn `MOI` về phía đầu.
- Mỗi đơn `MOI` được gán tối đa một lần.
- Cuối cùng `del orders[write:]` cắt phần đuôi một lần.

Độ phức tạp:

```text
O(n)
```

`del orders[k:]` ở cuối chỉ chạy một lần nên chấp nhận được: thao tác này không dịch các phần tử phía trước `k`, chỉ cắt phần đuôi. Chi phí này không lặp lại trong vòng lặp nên tổng thể vẫn là `O(n)`.

---

## 5. Các bẫy dữ liệu

- Bẫy 1: `drop_cancelled` giữ nguyên thứ tự các đơn còn lại.
- Bẫy 2: `merge_duplicates` chỉ so sánh đơn liền kề; `A, B, A` không gộp.
- Bẫy 3: danh sách rỗng hoặc một đơn không báo lỗi; đảo một đơn giữ nguyên.
- Bẫy 4: 200.000 đơn, bỏ 100.000 đơn hủy trong `O(n)`.
- Bẫy 5: mọi lỗi nhập đều in thông báo và quay lại menu, không dừng chương trình.
```

---

## 2. `don_thuoc.py`

```python
"""Các hàm xử lý đơn thuốc Pharmacity."""


def make_orders():
    """Trả về danh sách 9 đơn mẫu.

    Có 2 đơn HUY ban đầu.
    PC1003 bị gửi trùng liền nhau 3 lần.
    PC1005 bị gửi trùng liền nhau 2 lần.
    """
    return [
        ["PC1001", "MOI", 120000],
        ["PC1002", "HUY", 150000],
        ["PC1003", "MOI", 200000],
        ["PC1003", "MOI", 200000],
        ["PC1003", "MOI", 200000],
        ["PC1004", "HUY", 180000],
        ["PC1005", "MOI", 250000],
        ["PC1005", "MOI", 250000],
        ["PC1006", "MOI", 300000],
    ]


def compact(orders):
    """Dồn các đơn MOI lên đầu, giữ thứ tự giữa chúng.

    Hàm sửa danh sách tại chỗ và trả về số lần gán.
    Phần tử từ chỉ số write trở đi không còn ý nghĩa.
    """
    write = 0
    so_lan_gan = 0

    for read in range(len(orders)):
        if orders[read][1] == "MOI":
            if write != read:
                orders[write] = orders[read]
                so_lan_gan += 1
            write += 1

    return so_lan_gan


def drop_cancelled(orders):
    """Bỏ các đơn HUY tại chỗ.

    Giữ nguyên thứ tự các đơn MOI.
    Trả về số đơn hủy đã bỏ.
    """
    write = 0
    removed = 0

    for read in range(len(orders)):
        if orders[read][1] == "MOI":
            if write != read:
                orders[write] = orders[read]
            write += 1
        else:
            removed += 1

    del orders[write:]
    return removed


def merge_duplicates(orders):
    """Gộp các đơn trùng mã liền nhau, giữ đơn đầu mỗi nhóm.

    Trả về số đơn bị gộp.
    """
    if not orders:
        return 0

    write = 1
    merged = 0

    for read in range(1, len(orders)):
        if orders[read][0] != orders[write - 1][0]:
            if write != read:
                orders[write] = orders[read]
            write += 1
        else:
            merged += 1

    del orders[write:]
    return merged


def reverse_in_place(orders):
    """Đảo thứ tự danh sách tại chỗ bằng hai chỉ số."""
    left = 0
    right = len(orders) - 1

    while left < right:
        orders[left], orders[right] = orders[right], orders[left]
        left += 1
        right -= 1


def nhan_don(orders, ma_don, so_tien):
    """Thêm đơn mới vào cuối danh sách."""
    orders.append([ma_don, "MOI", so_tien])


def huy_don(orders, ma_don):
    """Chuyển các đơn MOI có mã ma_don sang HUY.

    Trả về số đơn đã hủy.
    """
    count = 0

    for order in orders:
        if order[0] == ma_don and order[1] == "MOI":
            order[1] = "HUY"
            count += 1

    return count
```

---

## 3. `main.py`

```python
"""Chương trình CLI Pharmacity Order Cleanup."""

from don_thuoc import (
    make_orders,
    drop_cancelled,
    merge_duplicates,
    reverse_in_place,
    nhan_don,
    huy_don,
)


def is_valid_ma_don(ma_don):
    """Kiểm tra mã đơn dạng PC + 4 chữ số."""
    return (
        len(ma_don) == 6
        and ma_don[:2] == "PC"
        and ma_don[2:].isdigit()
    )


def is_positive_int(text):
    """Kiểm tra chuỗi có phải số nguyên dương."""
    return text.isdigit() and int(text) > 0


def in_danh_sach_don(orders):
    """In danh sách đơn ra màn hình."""
    if not orders:
        print("Danh sách đơn trống.")
        return

    print("Danh sách đơn:")
    for i, order in enumerate(orders, start=1):
        ma_don, trang_thai, so_tien = order
        print(f"{i}. {ma_don} | {trang_thai} | {so_tien}")


def main():
    orders = make_orders()

    while True:
        print("===== PHARMACITY - ĐƠN ONLINE TRONG NGÀY =====")
        print("1. Xem danh sách đơn")
        print("2. Nhận đơn")
        print("3. Hủy đơn")
        print("4. Dọn danh sách")
        print("5. Thoát")

        try:
            lua_chon = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break

        if lua_chon == "1":
            in_danh_sach_don(orders)

        elif lua_chon == "2":
            ma_don = input("Mã đơn: ").strip().upper()
            so_tien_text = input("Số tiền: ").strip()

            if not is_valid_ma_don(ma_don):
                print("Mã đơn không hợp lệ.")
                continue

            if not is_positive_int(so_tien_text):
                print("Số tiền không hợp lệ.")
                continue

            nhan_don(orders, ma_don, int(so_tien_text))
            print("Đã nhận đơn.")

        elif lua_chon == "3":
            ma_don = input("Mã đơn: ").strip().upper()

            if not is_valid_ma_don(ma_don):
                print("Mã đơn không hợp lệ.")
                continue

            so_don_huy = huy_don(orders, ma_don)

            if so_don_huy == 0:
                print("Không tìm thấy đơn để hủy.")
            else:
                print(f"Đã hủy {so_don_huy} đơn.")

        elif lua_chon == "4":
            print("1. Bỏ đơn hủy  2. Gộp đơn trùng liền nhau  3. Đảo thứ tự")
            thao_tac = input("Chọn thao tác: ").strip()

            if thao_tac == "1":
                so_da_bo = drop_cancelled(orders)
                print(f"Đã bỏ {so_da_bo} đơn hủy. Còn {len(orders)} đơn.")

            elif thao_tac == "2":
                so_da_gop = merge_duplicates(orders)
                print(f"Đã gộp {so_da_gop} đơn trùng. Còn {len(orders)} đơn.")

            elif thao_tac == "3":
                reverse_in_place(orders)
                print("Đã đảo thứ tự danh sách.")

            else:
                print("Lựa chọn không hợp lệ.")

        elif lua_chon == "5":
            break

        else:
            print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()
```

---

Chạy kiểm tra:

```bash
python kiem_tra.py
```

Nếu thư mục khởi đầu có sẵn tên hàm/ tham số khác trong `don_thuoc.py`, bạn cần giữ đúng tên và tham số của file gốc; phần logic có thể giữ như trên.