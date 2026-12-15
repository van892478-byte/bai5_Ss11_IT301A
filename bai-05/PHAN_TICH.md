# Phân tích và thiết kế: hàng đợi thanh toán MoMo

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem hàng đợi | Không có | Từng dòng `<mã> \| <sđt> \| <tiền>`, cuối cùng `Đang chờ: <n> yêu cầu` | Hàng đợi rỗng $\rightarrow$ `Không có yêu cầu đang chờ.` |
| 2. Gửi yêu cầu | `số điện thoại` (`str`), `số tiền` (`str`) | `Đã nhận <mã>: <tiền>.` (thêm cuối hàng đợi, mã `YCxxxxx` tự tăng) | Bẫy 4: SĐT sai $\rightarrow$ `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`; tiền sai $\rightarrow$ `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 50.000.000` |
| 3. Xử lý yêu cầu | `k` (`str`, số nguyên dương) | Từng dòng `Đã xử lý <mã>: <tiền>` theo thứ tự gửi (`popleft`) | Bẫy 1: `k > len` xử lý hết. Bẫy 4: `k` sai $\rightarrow$ `Lỗi: Số yêu cầu phải là số nguyên dương`; hàng trống $\rightarrow$ `Lỗi: Không có yêu cầu đang chờ` |
| 4. Đo ba cách cài hàng đợi | Không có | Bảng `n \| list.pop(0) (ms) \| LinkedQueue (ms) \| deque (ms)` cho `20000, 40000, 80000` và dòng byte 80.000 phần tử | Bẫy 2 & 3: dựng ba hàng đợi ngoài phần tính giờ, bộ nhớ đo bằng `sys.getsizeof` trên máy chạy thật |
| 5. Thoát / menu sai | Lựa chọn menu `1..5` (`str`) | `5`: `MoMo cảm ơn bạn!` và thoát | Bẫy 4: ngoài `1..5` $\rightarrow$ `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và tiếp tục vòng lặp |

## 2. Luồng chương trình

```text
1. Khởi tạo queue = make_queue() (4 yêu cầu mẫu YC00001..YC00004).
2. Lặp vô hạn:
   a. In menu chính (show_menu) và đọc lựa chọn (1-5).
   b. Chọn 1: nếu queue.requests rỗng in "Không có yêu cầu đang chờ."; ngược lại duyệt và in từng yêu cầu + "Đang chờ: <n> yêu cầu".
   c. Chọn 2: đọc SĐT và số tiền -> gọi submit() trong try/except -> in "Đã nhận ..." hoặc "Lỗi: ...".
   d. Chọn 3: đọc k -> gọi process() trong try/except -> in từng yêu cầu đã xử lý hoặc "Lỗi: ...".
   e. Chọn 4: gọi bench_drain((20000, 40000, 80000)) và memory_report(80000) rồi in bảng kết quả.
   f. Chọn 5: in "MoMo cảm ơn bạn!" và dừng vòng lặp.
   g. Khác: in thông báo lựa chọn không hợp lệ (1 đến 5).
```

## 3. Thời gian

| Cách | Lấy một phần tử (Big-O) | Lấy hết n phần tử (Big-O) |
|---|---|---|
| `list.pop(0)` | $O(n)$ (phải dịch toàn bộ các phần tử còn lại sang trái 1 vị trí) | $O(n^2)$ |
| `LinkedQueue` | $O(1)$ (chỉ đổi con trỏ `head` sang `head.next`) | $O(n)$ |
| `deque.popleft` | $O(1)$ (lấy trực tiếp ở đầu khối đầu tiên của deque) | $O(n)$ |

Phiên bản Python, máy đo: Python 3.13.13 trên Windows.

| n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms) |
|---|---|---|---|
| 20.000 | 15.3 | 1.8 | 0.6 |
| 40.000 | 59.3 | 3.9 | 1.1 |
| 80.000 | 234.1 | 7.9 | 2.2 |

- **Khi `n` gấp đôi, mỗi cột tăng bao nhiêu lần:**
  - `list.pop(0)`: tăng **3.88x** (20k $\rightarrow$ 40k) và **3.95x** (40k $\rightarrow$ 80k), tức tăng ~4 lần, khớp với $O(n^2)$.
  - `LinkedQueue`: tăng **2.17x** và **2.03x**, tức tăng ~2 lần, khớp với $O(n)$.
  - `deque.popleft`: tăng **1.83x** và **2.00x**, tức tăng ~2 lần, khớp với $O(n)$, và nhanh hơn `LinkedQueue` khoảng 3–4 lần nhờ cài đặt bằng ngôn ngữ C.

## 4. Bộ nhớ

- Số đo thật trên máy với `80.000` phần tử (`sys.getsizeof`):
  - `list`: **640.056 byte**
  - `deque`: **660.760 byte**
  - Chênh lệch giữa `list` và `deque` rất nhỏ (khoảng 3.2%, tương đương ~20.7 KB) vì `list` dùng một mảng con trỏ liên tiếp còn `deque` chia thành các khối bộ nhớ cố định (block) nối nhau.
- **So sánh `LinkedQueue` tự cài với `collections.deque`:**
  - **Tốc độ:** Cả hai cùng có độ phức tạp $O(1)$ cho mỗi thao tác hai đầu, nhưng `deque` được tối ưu ở mức C nên chạy nhanh hơn `LinkedQueue` viết bằng Python thuần khoảng 3–4 lần.
  - **Bộ nhớ:** `LinkedQueue` phải tạo thêm một đối tượng `Node` (chứa `value`, `next` và metadata đối tượng Python) cho mỗi phần tử, tốn bộ nhớ gấp nhiều lần so với mảng con trỏ khối của `deque`.
  - **Công sức bảo trì:** `LinkedQueue` phải tự viết, tự kiểm tra lỗi rỗng/cập nhật `head`, `tail`, `_size`; còn `deque` có sẵn trong thư viện chuẩn Python, ổn định và dễ bảo trì.

## 5. Kết luận

Với hệ thống ví MoMo cần xử lý hàng chục nghìn yêu cầu thanh toán mỗi đợt cao điểm:
- **Loại bỏ `list.pop(0)`** vì $O(n^2)$ khiến thời gian tăng gấp 4 khi lượng yêu cầu tăng gấp đôi, dễ gây nghẽn ở giờ cao điểm.
- **Chọn `collections.deque`** làm cấu trúc chính cho hàng đợi thanh toán vì vừa đạt $O(1)$ cho `append` và `popleft`, nhanh hơn `LinkedQueue` tự cài, tiết kiệm bộ nhớ hơn (không phải cấp phát `Node` rời rạc), lại có sẵn trong thư viện chuẩn giúp mã gọn và dễ bảo trì.
