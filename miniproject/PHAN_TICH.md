# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** Trần Tùng Dương
- **Lớp:** CNTT03 (KS25_CNTT3)
- **Link repository:**
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** Windows, Python 3.10+

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | LinkedQueue | enqueue O(1), dequeue O(1), size O(1) | Vào cuối ra đầu đúng tính chất FIFO, không phải dồn mảng khi gọi xe ở đầu hàng | list Python |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai LinkedQueue riêng biệt | dequeue O(1) | Tách riêng giúp kiểm soát chính xác thứ tự gọi luân phiên mà không cần duyệt tìm xe ưu tiên | Một hàng đợi duy nhất |
| Xe rời hàng chờ | LinkedQueue.roi_hang(value) | O(n) | Giữ nguyên cấu trúc hàng đợi có sẵn, chỉ duyệt tìm và ngắt liên kết một lần, cập nhật lại tail nếu xóa cuối | Tạo list mới sao chép lại |
| Lịch sạc có Hoàn tác, Làm lại | list kết hợp 2 LinkedStack | push/pop/clear O(1) và insert/pop tại vị trí O(n) | Stack hoạt động theo nguyên lý LIFO rất phù hợp để hoàn tác thao tác gần nhất và làm lại theo đúng thứ tự ngược lại | Chỉ lưu bản sao toàn bộ danh sách sau mỗi thao tác |
| Danh sách 5 xe vừa gọi | deque(maxlen=5) hoặc list giới hạn 5 phần tử | append O(1) | Tự động giữ tối đa 5 xe gần nhất, đọc nhanh | Lưu toàn bộ lịch sử không giới hạn |
| Tính tiền theo bậc | Đệ quy trên list các bộ | O(b) với b là số bậc giá | Đúng yêu cầu bài toán, chia nhỏ số kWh qua từng bậc giá gọn gàng, không dùng vòng lặp | Vòng lặp for/while |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Có con trỏ tail trỏ trực tiếp tới nút cuối nên chỉ cần nối nút mới và cập nhật tail. |
| LinkedQueue.dequeue | O(1) | Có con trỏ head trỏ trực tiếp tới nút đầu nên chỉ cần dời head sang head.next. |
| LinkedQueue.roi_hang | O(n) | Phải duyệt tuần tự từ head để tìm nút có giá trị khớp và nút đứng trước nó. |
| LichSac.huy_lich | O(n) | Tìm vị trí biển số và gọi pop(vi_tri) trên list cần dịch các phần tử phía sau. |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | Gọi ds_lich.insert(...) để khôi phục đúng vị trí cũ trên list. |
| TramSac.xe_den | O(1) | Chuẩn hóa dữ liệu rồi gọi enqueue vào một trong hai LinkedQueue. |
| TramSac.goi_xe | O(1) | Gọi dequeue từ một trong hai LinkedQueue. |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

Nhận xét: Khi n gấp đôi, thời gian của list tăng khoảng 4 lần vì mỗi lệnh pop(0) phải dịch toàn bộ phần tử còn lại. Trong khi đó thời gian của LinkedQueue và deque chỉ tăng khoảng 2 lần vì mỗi thao tác lấy đầu đều là O(1). Do đó với hàng chờ lớn, VoltGo nên dùng LinkedQueue, không dùng list.pop(0)

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | O(n) | Duyệt qua từng phiên một lần và cộng dồn trường "kwh", trả về 0 nếu danh sách rỗng. |
| ai_bo_phien_xong | Sai | O(n^2) | Vừa duyệt vòng for vừa gọi ds_phien.remove(phien) làm biến đổi trực tiếp list đầu vào và bỏ sót phần tử liền kề khi hai phiên "xong" đứng cạnh nhau |
| ai_dem_luot | Đúng | O(n^2) | Cho kết quả đúng nhưng mỗi lượt lặp đều tạo list mới và gọi ds_bien_so.count(bs) gây độ phức tạp bình phương; nên dùng dict để đạt O(n) |