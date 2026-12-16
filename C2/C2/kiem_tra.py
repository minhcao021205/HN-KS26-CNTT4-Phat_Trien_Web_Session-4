"""Bài C2 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html)
Kiểm tệp khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_html import BaiKiem
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

k = BaiKiem(__file__, "C2")
k.bo_khung(tieu_de="Phiếu báo hỏng – Ký túc xá khu C")
k.dong_the()
k.long_nhau()
k.khong_dung_s03()
k.dan_y([(1, "Phiếu báo hỏng đồ dùng trong phòng")])
k.bieu_mau("Biểu mẫu gửi tới /bao-hong, họ tên và số phòng không lộ trên địa chỉ", action="/bao-hong", method="post")
k.o_trong_bieu_mau()
k.o_nhap("ho_ten", "Ô họ tên: tên trường ho_ten, nhãn \"Họ tên\"", kieu="text", nhan="Họ tên")
k.o_nhap("so_phong", "Ô số phòng: tên trường so_phong, nhãn \"Số phòng\"", kieu="text", nhan="Số phòng")
k.o_nhap("do_hong", "Ô đồ bị hỏng: tên trường do_hong, nhãn \"Đồ bị hỏng\"", kieu="text", nhan="Đồ bị hỏng")
k.moi_o_co_nhan()
k.moi_o_co_name()
k.quy_uoc_id_name()
k.nut("submit", "Gửi phiếu", "Nút \"Gửi phiếu\" gửi biểu mẫu")
k.ket_luan()
