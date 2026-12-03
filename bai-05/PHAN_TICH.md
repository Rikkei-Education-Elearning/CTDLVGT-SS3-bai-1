# Phân tích lỗi: số cách đi trò chơi “Lì xì”

## 1. Liệt kê tay; giá trị đúng của cơ sở

| Số ô | Các cách đi | Số cách |
|---:|---|---:|
| 2 | 1-1, 2 | 2 |
| 3 | 1-1-1, 1-2, 2-1 | 3 |
| 4 | 1-1-1-1, 1-1-2, 1-2-1, 2-1-1, 2-2 | 5 |

Cơ sở đúng: `route_count(0) = 1` (đã ở đích, không cần đi lượt nào) và `route_count(1) = 1`. Công thức đệ quy là `route_count(n) = route_count(n - 1) + route_count(n - 2)` với `n >= 2`. Trường hợp cơ sở `return cells` sai vì tại `cells == 0` trả về 0 thay vì 1; đồng thời nó trả số âm cho bản đồ âm.

## 2. Ba câu hỏi kiểm tra (mã hiện tại); cells âm

1. **Trường hợp cơ sở có đúng không?** Không. `if cells <= 1: return cells` cho `route_count(0) = 0`, nhưng đúng phải là 1. Với `cells == 1` thì trả 1 là đúng.
2. **Ghép kết quả bài toán nhỏ có đúng không?** Đúng với `cells >= 2`: bước đầu đi 1 ô hoặc 2 ô tạo hai nhóm cách đi rời nhau, lần lượt có `route_count(cells - 1)` và `route_count(cells - 2)` cách.
3. **Mỗi lần gọi có tiến về cơ sở không?** Có với `cells >= 2`, vì hai lời gọi nhận đối số nhỏ hơn. Với `cells <= 1` hàm dừng ngay.

Với `cells` âm, mã hiện tại trả lại chính số âm đó do điều kiện cơ sở `cells <= 1`. Kết quả đúng phải là 0.

## 3. Cây lời gọi `route_count(5)`

```text
route_count(5)
├── route_count(4)
│   ├── route_count(3)
│   │   ├── route_count(2)
│   │   │   ├── route_count(1)
│   │   │   └── route_count(0)
│   │   └── route_count(1)
│   └── route_count(2)
│       ├── route_count(1)
│       └── route_count(0)
└── route_count(3)
    ├── route_count(2)
    │   ├── route_count(1)
    │   └── route_count(0)
    └── route_count(1)
```

`route_count(3)` xuất hiện 2 lần; `route_count(2)` xuất hiện 3 lần. Các lời gọi trùng lặp là lý do đệ quy trực tiếp làm lại nhiều phép tính.

## 4. Số lời gọi đo được

Đếm mọi lần vào hàm, gồm cả các lần chạm trường hợp cơ sở:

| n | Số lời gọi |
|---:|---:|
| 10 | 177 |
| 20 | 21.891 |
| 25 | 392.835 |

Bản đồ 40 ô làm màn hình có vẻ đứng yên vì đệ quy trực tiếp tính đi tính lại cùng các giá trị con; số lời gọi tăng theo cấp số nhân (O(2^n)).

## 5. Cách cải thiện; số lần tính với 80 ô; Big-O

Chọn cách lặp từ bài toán nhỏ lên: giữ hai kết quả liên tiếp và tính mỗi giá trị một lần. Với 80 ô, khởi tạo hai trường hợp cơ sở 0 và 1, sau đó thực hiện **79 phép cộng** cho các ô 2 đến 80. Độ phức tạp thời gian O(n), bộ nhớ phụ O(1). Mã đã sửa trong `li_xi.py` cũng trả 0 cho số ô âm và 1 cho bản đồ 0 ô.

## 6. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả sau khi sửa |
|---:|---:|---:|
| 0 | 1 | 1 |
| 4 | 5 | 5 |
| -3 | 0 | 0 |
