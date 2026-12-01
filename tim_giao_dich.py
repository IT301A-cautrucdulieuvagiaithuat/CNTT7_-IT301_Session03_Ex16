
"""Tra cứu giao dịch theo mã cho tổng đài chăm sóc khách hàng ví MoMo."""


def normalize(code):
    """Có sẵn. Chuẩn hóa mã giao dịch: bỏ khoảng trắng hai đầu, đổi sang chữ in hoa."""
    return code.strip().upper()


def find_transaction(codes, target, index=0):
    """Vị trí (bắt đầu từ 0) của giao dịch đầu tiên, tính từ vị trí index, có mã bằng target sau khi chuẩn hóa; không có thì -1."""

    # Điều kiện dừng
    if index >= len(codes):
        return -1

    # Nếu tìm thấy mã giao dịch
    if normalize(codes[index]) == normalize(target):
        return index

    # Tiếp tục tìm ở vị trí tiếp theo
    return find_transaction(codes, target, index + 1)


def count_matches(codes, target, index=0):
    """Số giao dịch, tính từ vị trí index, có mã bằng target sau khi chuẩn hóa."""

    # Điều kiện dừng
    if index >= len(codes):
        return 0

    # Nếu mã hiện tại trùng thì cộng 1
    if normalize(codes[index]) == normalize(target):
        return 1 + count_matches(codes, target, index + 1)

    # Nếu không trùng thì tiếp tục đếm
    return count_matches(codes, target, index + 1)


def search_message(codes, target):
    """Thông báo cho nhân viên tổng đài."""

    # Chuẩn hóa mã cần tìm
    target = normalize(target)

    # Kiểm tra mã trống
    if target == "":
        return "Mã giao dịch trống, vui lòng nhập lại."

    # Tìm vị trí đầu tiên
    position = find_transaction(codes, target)

    # Không tìm thấy
    if position == -1:
        return f"Không tìm thấy giao dịch {target}."

    # Đếm số lần xuất hiện
    total = count_matches(codes, target)

    # Trường hợp mã bị trùng
    if total > 1:
        return (
            f"Tìm thấy {target} ở dòng {position + 1} "
            f"(mã xuất hiện {total} lần, cần kiểm tra trùng)."
        )

    # Trường hợp chỉ xuất hiện một lần
    return f"Tìm thấy {target} ở dòng {position + 1}."


if __name__ == "__main__":
    codes = ["MM2401", " mm2402", "MM2403 ", "MM2402", "MM2405"]

    print(search_message(codes, "MM2403"))
    print(search_message(codes, "mm2405 "))
    print(search_message(codes, "MM2402"))
    print(search_message(codes, "MM9999"))
    print(search_message([], "MM2401"))
    print(search_message(codes, "   "))
