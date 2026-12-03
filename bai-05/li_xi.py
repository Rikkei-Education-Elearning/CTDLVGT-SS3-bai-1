"""Đếm số cách đi hết bản đồ trò chơi Lì xì."""


def route_count(cells):
    """Đếm số cách đi cells ô, mỗi lượt đi 1 hoặc 2 ô.

    Bản đồ 0 ô đã ở đích nên có một cách (không đi lượt nào).
    Bản đồ âm không có cách đi.
    """
    if cells < 0:
        return 0
    if cells == 0:
        return 1
    if cells == 1:
        return 1

    # Mỗi vị trí được tính đúng một lần, từ các bản đồ nhỏ hơn.
    two_back, one_back = 1, 1
    for _ in range(2, cells + 1):
        two_back, one_back = one_back, one_back + two_back
    return one_back


if __name__ == "__main__":
    for cells in (1, 2, 5, 10):
        print(f"Bản đồ {cells} ô:", route_count(cells), "cách đi")
    print("Bản đồ 0 ô (đã ở đích):", route_count(0), "cách đi")
    print("Bản đồ 40 ô:", route_count(40), "cách đi")
    print("Bản đồ 80 ô:", route_count(80), "cách đi")
