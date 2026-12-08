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