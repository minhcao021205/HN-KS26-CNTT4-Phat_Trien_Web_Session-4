"""Bài C3 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html)
Kiểm tệp khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_html import BaiKiem
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

k = BaiKiem(__file__, "C3")
k.bo_khung(tieu_de="Ngày hội Giọt Hồng – Đăng ký hiến máu")
k.dong_the()
k.long_nhau()
k.khong_dung_s03()
k.bieu_mau("Biểu mẫu gửi tới /hien-mau bằng post", action="/hien-mau", method="post")
k.o_trong_bieu_mau()
k.o_nhap("ho_ten", "Họ tên: bắt buộc nhập", kieu="text", nhan="Họ tên", bat_buoc=True)
k.o_nhap("email", "Thư điện tử: trình duyệt kiểm định dạng, được để trống", kieu="email", nhan="Thư điện tử", bat_buoc=False)
k.o_nhap("so_dien_thoai", "Số điện thoại: bắt buộc, đúng 10 chữ số bắt đầu bằng 0, giữ chữ số 0 đầu",
         kieu="tel", nhan="Số điện thoại", bat_buoc=True,
         khop_mau=(["0912000345", "0388111222"], ["091200034", "09120003456", "1912000345", "0912 000 345", "abc"]))
k.o_nhap("can_nang", "Cân nặng: bắt buộc, là số từ 45 đến 120", kieu="number", nhan="Cân nặng", bat_buoc=True, min="45", max="120")
k.o_nhap("ngay_hien", "Ngày muốn hiến: bắt buộc, chọn trên lịch", kieu="date", nhan="Ngày muốn hiến", bat_buoc=True)
k.moi_o_co_nhan()
k.moi_o_co_name()
k.quy_uoc_id_name()
k.nut("submit", "Gửi đăng ký", "Nút \"Gửi đăng ký\" gửi biểu mẫu")
k.ket_luan()
