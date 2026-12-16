## C2. Phiếu báo hỏng ở ký túc xá

- Mức: Cơ bản (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: GET và POST, nhãn gắn với ô, tên trường (Lesson 01)

**Bối cảnh.** Ký túc xá khu C đặt một máy tính dùng chung ở sảnh để sinh viên gửi phiếu báo hỏng. Sau một tuần, ban quản lý nhận ba lời phàn nàn:

- Ai mở lịch sử của máy ở sảnh cũng đọc được họ tên và số phòng của người gửi trước.
- Bấm vào chữ "Số phòng", con trỏ không vào ô; người lớn tuổi gõ nhầm sang ô khác.
- Phiếu tới tay thợ sửa không có phần "Đồ bị hỏng", dù người gửi đã gõ.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu C2, 390 px](mau/mau_390.png)

Ở máy tính (1280 px):

![Giao diện mẫu C2, 1280 px](mau/mau_1280.png)

**Yêu cầu.** Tìm nguyên nhân của từng lời phàn nàn và sửa `starter/index.html`. Giữ địa chỉ nhận, chữ của nhãn và nút. Quy ước của môn: `id` nối bằng gạch ngang, `name` nối bằng gạch dưới.

Tệp phát: `C2.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html`.

**Đầu ra.** Tệp `index.html` đã sửa. Ví dụ gửi họ tên "Tô Gia Hân", phòng `C3-412`, đồ hỏng "Vòi sen rỉ nước", mở tệp trực tiếp rồi đọc thanh địa chỉ:

| Bản | Thanh địa chỉ sau khi bấm gửi |
|---|---|
| Trước khi sửa | Địa chỉ kết thúc bằng `/bao-hong?ho_ten=T%C3%B4+Gia+H%C3%A2n&so_phong=C3-412` (thiếu đồ hỏng) |
| Sau khi sửa | Địa chỉ chỉ kết thúc bằng `/bao-hong`, không có dấu `?` và không có dữ liệu nào |

Bản đã sửa gửi ba cặp `ho_ten`, `so_phong`, `do_hong` trong thân yêu cầu, thanh địa chỉ không hiện. Muốn tự nhìn ba cặp này: tạm đổi `post` thành `get`, gửi một lần, đọc thanh địa chỉ, rồi đổi lại `post`.

**Tự kiểm.** Trong thư mục `C2`, chạy `python kiem_tra.py`.
