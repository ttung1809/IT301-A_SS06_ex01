"""Các hàm xử lý đơn thuốc Pharmacity."""

def make_orders():
    """Trả về 9 đơn mẫu..."""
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
    """Dồn các đơn MOI lên đầu, giữ thứ tự. Trả về số lần gán."""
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
    """Bỏ đơn HUY tại chỗ. Trả về số đơn đã bỏ."""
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
    """Gộp các đơn trùng mã liền nhau, giữ đơn đầu. Trả về số đơn bị gộp."""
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
    """Đảo thứ tự tại chỗ bằng hai chỉ số."""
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
    """Chuyển các đơn MOI có mã ma_don sang HUY. Trả về số đơn đã hủy."""
    count = 0
    for order in orders:
        if order[0] == ma_don and order[1] == "MOI":
            order[1] = "HUY"
            count += 1
    return count