## C3. Phiếu đăng ký hiến máu ngày hội Giọt Hồng

- Mức: Cơ bản (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: kiểu ô, thuộc tính xác thực (Lesson 02)

**Bối cảnh.** Đoàn khoa mở phiếu đăng ký hiến máu. Năm ngoái phiếu toàn ô chữ: có bạn ghi cân nặng "khoảng 50", số điện thoại thiếu một chữ số, ngày hiến ghi "thứ Bảy tuần sau". Đoàn khoa mất cả buổi gọi điện hỏi lại, vài bạn cân dưới 45 kg vẫn được xếp lịch rồi bị từ chối tại chỗ.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu C3, 390 px](mau/mau_390.png)

Ở máy tính (1280 px):

![Giao diện mẫu C3, 1280 px](mau/mau_1280.png)

**Yêu cầu.** Sửa `starter/index.html` để trình duyệt chặn dữ liệu sai trước khi gửi, theo bảng dưới. Giữ nhãn, `id`, `name`.

| Ô | Quy tắc |
|---|---|
| Họ tên | Bắt buộc |
| Thư điện tử | Được để trống; đã gõ thì phải đúng dạng thư điện tử |
| Số điện thoại | Bắt buộc; đúng 10 chữ số, bắt đầu bằng 0 |
| Cân nặng (kg) | Bắt buộc; là số nguyên (làm tròn theo kg), từ 45 đến 120 |
| Ngày muốn hiến | Bắt buộc; chọn trên lịch |

Tệp phát: `C3.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html` (năm ô đều là ô chữ, chưa kiểm gì).

**Đầu ra.** Tệp `index.html`. Ví dụ đo trên trình duyệt (thông báo đổi theo trình duyệt, không cần thuộc):

| Dữ liệu gõ | Bản khởi đầu | Bản đã sửa |
|---|---|---|
| Cân nặng 40, các ô khác đúng | Gửi đi `can_nang=40` | Bị chặn, con trỏ ở ô cân nặng |
| Số điện thoại `091200034` | Gửi đi | Bị chặn ở ô số điện thoại |
| Thư điện tử trống, các ô khác đúng | Gửi đi | Gửi đi, có cặp `email=` rỗng |

**Tự kiểm.** Trong thư mục `C3`, chạy `python kiem_tra.py`.
