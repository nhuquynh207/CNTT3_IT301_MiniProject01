# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:Nguyễn Như Quỳnh**
- **Lớp:CNTT3**
- **Link repository:**
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:**

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và lý do |
|---|---|---|---|---|
| Hàng xe chờ | LinkedQueue | enqueue O(1), dequeue O(1), size O(1), roi_hang O(n) | Thêm xe vào cuối và lấy xe ở đầu nhanh, không phải dịch chuyển phần tử. | List vì pop(0) phải dịch chuyển các phần tử còn lại. |
| Gọi xe ưu tiên và thường | Hai LinkedQueue và biến đếm dem_uu_tien | goi_xe O(1), so_xe_cho O(1) | Chia thành hai hàng riêng để dễ quản lý và gọi xe theo quy tắc 3 xe ưu tiên, 1 xe thường. | Một hàng chờ chung vì phải tìm và phân loại xe khi gọi. |
| Xe rời hàng chờ | LinkedQueue.roi_hang() | O(n) | Duyệt tìm xe theo biển số và xóa xe cần thiết. | Dict hoặc set vì đề không cho phép sử dụng để tra cứu nhanh. |
| Lịch sạc, hoàn tác và làm lại | List kết hợp hai LinkedStack | dat_lich O(n), huy_lich O(n), hoan_tac O(n) hoặc O(1), lam_lai O(n) hoặc O(1) | List lưu lịch sạc theo thứ tự, Stack lưu các thao tác để hoàn tác và làm lại. | Chỉ dùng List vì khó lưu và khôi phục các thao tác trước đó. |
| Lưu 5 xe vừa gọi | collections.deque(maxlen=5) | append O(1) | Tự động loại bỏ xe cũ nhất khi thêm xe mới và đã đủ 5 phần tử. | List vì phải tự kiểm tra và xóa xe cũ. |
| Tính tiền sạc | Đệ quy | O(b), b là số bậc giá | Tính tiền lần lượt theo từng bậc giá. | Vòng lặp, sum, map, reduce vì không đúng yêu cầu đề bài. |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O | Lý do |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Thêm node mới vào cuối hàng bằng tail. |
| LinkedQueue.dequeue | O(1) | Lấy node đầu hàng và cập nhật head. |
| LinkedQueue.roi_hang | O(n) | Phải duyệt hàng để tìm xe cần xóa. |
| LichSac.huy_lich | O(n) | Tìm biển số rồi xóa khỏi danh sách lịch. |
| LichSac.hoan_tac (thao tác hủy) | O(n) | Chèn lại biển số vào đúng vị trí cũ. |
| TramSac.xe_den | O(n) | Kiểm tra xe đã có trong hai hàng chờ hay chưa. |
| TramSac.goi_xe | O(1) | Lấy xe bằng dequeue và lưu vào deque. |

## 3. Số đo hiệu năng

Kết quả đo trên máy tính:

(Dán bảng kết quả từ chức năng 10 vào đây)

**Nhận xét:**

Khi số lượng phần tử tăng từ 20.000 lên 40.000 rồi 80.000, thời gian chạy của List tăng nhanh hơn vì pop(0) phải dịch chuyển các phần tử còn lại.

Trong khi đó, LinkedQueue và Deque lấy phần tử ở đầu nhanh hơn vì chỉ cần cập nhật ở đầu hàng.

List có tổng độ phức tạp O(n²) khi lấy hết phần tử bằng pop(0). LinkedQueue và Deque có tổng độ phức tạp O(n).

Vì vậy, LinkedQueue hoặc Deque phù hợp hơn List khi quản lý hàng chờ có nhiều xe.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đánh giá | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | O(n) | Duyệt qua danh sách và cộng số kWh của từng phiên. Nếu danh sách rỗng thì trả về 0. |
| ai_bo_phien_xong | Sai | O(n²) | Vừa duyệt vừa xóa phần tử nên có thể bỏ sót phiên có trạng thái xong. Hàm còn làm thay đổi danh sách ban đầu. |
| ai_dem_luot | Đúng nhưng chậm | O(n²) | Kết quả đếm đúng nhưng phải kiểm tra trùng và đếm lại nhiều lần nên mất thời gian khi dữ liệu lớn. |

**Nhận xét:**

- ai_tong_kwh: Giữ lại vì hàm hoạt động đúng.
- ai_bo_phien_xong: Cần sửa vì có thể bỏ sót dữ liệu và làm thay đổi danh sách ban đầu.
- ai_dem_luot: Có thể giữ lại nếu dữ liệu ít, nhưng cần cải thiện nếu dữ liệu lớn.
