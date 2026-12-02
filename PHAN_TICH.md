
# Phân tích và thiết kế: số cách chọn hộp quà

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `choose_count_v1(n, k)` | `n`: int - số ô quà; `k`: int - số ô cần chọn | Số cách chọn k ô trong n ô, không kể thứ tự | `0` nếu `n < 0`, `k < 0` hoặc `k > n` |
| `choose_count_v2(n, k)` | `n`: int - số ô quà; `k`: int - số ô cần chọn | Số cách chọn k ô trong n ô, không kể thứ tự | `0` nếu `n < 0`, `k < 0` hoặc `k > n` |
| `prize_message(n, k)` | `n`: int - số ô quà; `k`: int - số ô cần chọn | Chuỗi thông báo số cách chọn | `n <= 0` hoặc `k <= 0`: `"Dữ liệu trò chơi không hợp lệ."`; `k > n`: `"Không đủ ô: cần chọn k ô nhưng chỉ có n ô."` |

## 2. Giải pháp 1

### Ý tưởng:

Sử dụng công thức Pascal để tính số tổ hợp.

Công thức:

C(n, k) = C(n-1, k-1) + C(n-1, k)

Ý nghĩa:

- Chọn một ô cụ thể: số cách chọn các ô còn lại là C(n-1, k-1).
- Không chọn ô đó: số cách chọn các ô còn lại là C(n-1, k).
- Cộng hai trường hợp lại sẽ có tổng số cách chọn k ô từ n ô.

Trường hợp cơ sở:

- Nếu k = 0: chỉ có 1 cách là không chọn ô nào.
- Nếu k = n: chỉ có 1 cách là chọn tất cả các ô.
- Nếu k < 0 hoặc k > n hoặc n < 0: trả về 0.

### Minh họa trên ví dụ ở mục 1:

Ví dụ chọn 2 ô trong 5 ô:

C(5, 2) = C(4, 1) + C(4, 2)

C(4, 1) = C(3, 0) + C(3, 1) = 1 + 3 = 4

C(4, 2) = C(3, 1) + C(3, 2) = 3 + 3 = 6

Vậy:

C(5, 2) = 4 + 6 = 10 cách.

### Mã giả:

```text
HÀM choose_count_v1(n, k):
    NẾU n < 0 HOẶC k < 0 HOẶC k > n:
        TRẢ VỀ 0

    NẾU k = 0 HOẶC k = n:
        TRẢ VỀ 1

    TRẢ VỀ choose_count_v1(n-1, k-1)
             + choose_count_v1(n-1, k)
```

### Ba câu hỏi kiểm tra (nếu là đệ quy):

1. Điều kiện dừng là gì?
   - n < 0, k < 0 hoặc k > n thì trả về 0.
   - k = 0 hoặc k = n thì trả về 1.

2. Mỗi lần gọi đệ quy, bài toán nhỏ đi như thế nào?
   - n giảm 1.
   - k giảm 1 ở nhánh thứ nhất.
   - k giữ nguyên ở nhánh thứ hai.
   - Vì n giảm liên tục nên cuối cùng sẽ gặp điều kiện dừng.

3. Hàm kết hợp kết quả từ các bài toán con như thế nào?
   - Cộng kết quả của hai nhánh đệ quy để thu được tổng số cách chọn.

### Độ sâu call stack lớn nhất:

O(n).

Vì mỗi lần gọi đệ quy, n giảm 1 cho đến khi gặp trường hợp cơ sở.

## 3. Giải pháp 2

### Ý tưởng:

Sử dụng công thức truy hồi nhân để tính tổ hợp.

Công thức:

C(n, k) = C(n, k-1) * (n-k+1) / k

Tối ưu bằng tính chất đối xứng:

C(n, k) = C(n, n-k)

Do đó, ta lấy k = min(k, n-k) để giảm số lần gọi đệ quy.

Trường hợp cơ sở:

- Nếu k = 0 thì trả về 1.
- Nếu n < 0, k < 0 hoặc k > n thì trả về 0.

### Minh họa trên ví dụ ở mục 1:

Ví dụ chọn 2 ô trong 5 ô:

C(5, 2) = C(5, 1) * (5-2+1) / 2

C(5, 1) = 5

C(5, 2) = 5 * 4 / 2 = 10

Vậy có 10 cách chọn 2 ô trong 5 ô.

### Mã giả:

```text
HÀM choose_count_v2(n, k):
    NẾU n < 0 HOẶC k < 0 HOẶC k > n:
        TRẢ VỀ 0

    k = MIN(k, n-k)

    NẾU k = 0:
        TRẢ VỀ 1

    TRẢ VỀ choose_count_v2(n, k-1)
             * (n-k+1) / k
```

Trong chương trình Python sử dụng `//` để thực hiện phép chia nguyên vì kết quả tổ hợp luôn là số nguyên.

### Ba câu hỏi kiểm tra (nếu là đệ quy):

1. Điều kiện dừng là gì?
   - n < 0, k < 0 hoặc k > n thì trả về 0.
   - k = 0 thì trả về 1.

2. Mỗi lần gọi đệ quy, bài toán nhỏ đi như thế nào?
   - n giữ nguyên.
   - k giảm 1 sau mỗi lần gọi.
   - Nhờ vậy, hàm tiến dần đến trường hợp k = 0.

3. Hàm kết hợp kết quả từ bài toán con như thế nào?
   - Lấy kết quả của bài toán con nhân với (n-k+1), sau đó chia nguyên cho k.

### Độ sâu call stack lớn nhất:

O(min(k, n-k)).

Vì chương trình giảm k sau khi đã tận dụng tính chất đối xứng của tổ hợp.

## 4. Đo thời gian và số lời gọi

### Bảng kết quả tham khảo

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số lời gọi GP1 | Số lời gọi GP2 |
|---|---|---|---|---|
| C(5, 2) | Rất nhanh | Rất nhanh | 19 | 3 |
| C(10, 5) | Rất nhanh | Rất nhanh | 503 | 5 |
| C(40, 20) | Rất chậm | Rất nhanh | 137846528820 (kết quả, không phải số lời gọi) | 20 |
| C(300, 150) | Không phù hợp để chạy | Rất nhanh | Không đo | 150 |

Lưu ý:
- Số lời gọi GP1 trong hai ví dụ nhỏ được tính theo cây đệ quy Pascal.
- Số lời gọi GP2 là số lời gọi theo đường đệ quy giảm k.
- Số lời gọi thực tế của GP1 tăng rất nhanh khi n và k tăng.
- Không lấy giá trị kết quả tổ hợp làm số lời gọi hàm.
- Thời gian chính xác cần được đo trên máy đang sử dụng, không nên tự điền số liệu giả định.

### Phiên bản Python và máy đo:

- Python: ghi phiên bản bằng lệnh `python --version`.
- Máy đo: ghi tên CPU, RAM và hệ điều hành của máy đang sử dụng.
- Dùng `time.perf_counter()` để đo thời gian thực thi.
- Nên đo nhiều lần và lấy thời gian trung bình đối với những trường hợp chạy nhanh.

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | O(2^n), tăng rất nhanh do có hai nhánh đệ quy | O(min(k, n-k)) |
| Bộ nhớ phụ, kể cả call stack (Big-O) | O(n) | O(min(k, n-k)) |
| Kết quả đo | Chạy tốt với dữ liệu nhỏ, chậm với dữ liệu lớn | Chạy nhanh với dữ liệu lớn |
| Dễ đọc, dễ bảo trì | Dễ hiểu vì dựa trên công thức Pascal | Cần hiểu thêm công thức truy hồi nhân và tính đối xứng |
| Phù hợp với bối cảnh | Phù hợp để học đệ quy và hiểu bản chất tổ hợp | Phù hợp với trò chơi cần tính số cách chọn nhanh |

### Giải pháp được chọn và lý do:

Chọn giải pháp 2 để sử dụng trong hàm `prize_message`.

Lý do:

- Có ít lần gọi đệ quy hơn.
- Tận dụng tính chất đối xứng C(n,k) = C(n,n-k).
- Xử lý được dữ liệu lớn như 40 ô hoặc 300 ô trong thời gian ngắn.
- Không cần sử dụng thư viện tính tổ hợp có sẵn.
- Đáp ứng yêu cầu của bài kiểm tra trong giới hạn 2 giây.

Ngoài ra, hàm `prize_message` sử dụng `@lru_cache(maxsize=None)` để lưu kết quả những lần gọi trước với cùng cặp tham số n và k.

## 6. Chạy tay

Ví dụ: C(5, 2).

| Bước | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| 1 | C(5,2) = C(4,1) + C(4,2) | C(5,2), k = min(2,3) = 2 |
| 2 | C(4,1) = C(3,0) + C(3,1) | C(5,2) = C(5,1) * 4 / 2 |
| 3 | C(3,0) = 1 | C(5,1) = C(5,0) * 5 / 1 |
| 4 | C(3,1) = C(2,0) + C(2,1) = 2 | C(5,0) = 1 |
| 5 | C(4,1) = 1 + 2 = 3 | C(5,1) = 1 * 5 / 1 = 5 |
| 6 | C(4,2) = C(3,1) + C(3,2) = 3 + 3 = 6 | C(5,2) = 5 * 4 / 2 = 10 |
| 7 | C(5,2) = 3 + 6 = 10 | Kết quả = 10 |

### Bài toán con bị tính lặp lại; tổng số lời gọi:

Với giải pháp 1:

- C(5,2) gọi C(4,1) và C(4,2).
- Cả hai nhánh tiếp tục gọi các bài toán con.
- Một số bài toán con như C(3,1), C(2,1), C(2,0) có thể xuất hiện nhiều lần.
- Tổng số lời gọi hàm là 19, tính cả lời gọi ban đầu.

Với giải pháp 2:

- C(5,2) gọi C(5,1).
- C(5,1) gọi C(5,0).
- C(5,0) là trường hợp cơ sở.
- Không có nhánh đệ quy thứ hai nên không phát sinh cây đệ quy phân nhánh.
- Tổng số lời gọi hàm là 3, tính cả lời gọi ban đầu.

Kết luận:

Giải pháp 1 có hiện tượng tính toán lặp lại nhiều bài toán con, làm tăng thời gian thực thi.

Giải pháp 2 giảm đáng kể số lần gọi hàm nhờ công thức truy hồi nhân và tính chất đối xứng của tổ hợp.
