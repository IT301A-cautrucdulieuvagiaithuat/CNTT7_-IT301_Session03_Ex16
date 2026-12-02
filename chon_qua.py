
"""Đếm số cách chọn ô quà trong trò chơi "Mở hộp may mắn" của ví MoMo."""

from functools import lru_cache


def choose_count_v1(n, k):
    """
    Đếm số cách chọn k ô khác nhau trong n ô, không kể thứ tự.
    Sử dụng công thức Pascal bằng đệ quy.
    """

    # Dữ liệu không hợp lệ
    if n < 0 or k < 0 or k > n:
        return 0

    # Trường hợp cơ sở:
    # Chọn 0 ô hoặc chọn toàn bộ n ô đều có 1 cách
    if k == 0 or k == n:
        return 1

    # Công thức Pascal:
    # C(n, k) = C(n-1, k-1) + C(n-1, k)
    return (
        choose_count_v1(n - 1, k - 1)
        + choose_count_v1(n - 1, k)
    )


def choose_count_v2(n, k):
    """
    Đếm số cách chọn k ô khác nhau trong n ô, không kể thứ tự.
    Sử dụng công thức truy hồi nhân, tối ưu hơn giải pháp v1.
    """

    # Dữ liệu không hợp lệ
    if n < 0 or k < 0 or k > n:
        return 0

    # C(n, k) = C(n, n-k)
    # Chọn k nhỏ hơn để giảm số lần đệ quy
    k = min(k, n - k)

    # Trường hợp cơ sở
    if k == 0:
        return 1

    # Công thức:
    # C(n, k) = C(n, k-1) * (n-k+1) / k
    return (
        choose_count_v2(n, k - 1)
        * (n - k + 1)
        // k
    )


@lru_cache(maxsize=None)
def prize_message(n, k):
    """
    Tạo thông báo trên màn hình trò chơi.
    Sử dụng choose_count_v2 để tính số cách chọn.
    """

    # Kiểm tra dữ liệu trò chơi
    if n <= 0 or k <= 0:
        return "Dữ liệu trò chơi không hợp lệ."

    # Không đủ ô để chọn
    if k > n:
        return f"Không đủ ô: cần chọn {k} ô nhưng chỉ có {n} ô."

    # Tính số cách chọn
    total = choose_count_v2(n, k)

    return f"Có {total} cách chọn {k} ô trong {n} ô."


if __name__ == "__main__":
    print(prize_message(5, 2))
    print(prize_message(10, 10))
    print(prize_message(4, 6))
    print(prize_message(0, 1))
    print(prize_message(40, 20))
    print(prize_message(60, 30))
