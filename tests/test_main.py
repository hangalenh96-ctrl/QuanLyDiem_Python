import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from main import doc_sinh_vien, tao_noi_dung, tinh_diem_tb, xep_loai


def test_tinh_diem_tb():
    assert tinh_diem_tb(8, 7) == 7.5
    assert tinh_diem_tb(4, 5) == 4.5
    assert tinh_diem_tb(9, 9.5) == 9.25


def test_xep_loai():
    assert xep_loai(8.5) == "Gioi"
    assert xep_loai(8) == "Gioi"
    assert xep_loai(7) == "Kha"
    assert xep_loai(6.5) == "Kha"
    assert xep_loai(5.5) == "Trung binh"
    assert xep_loai(5) == "Trung binh"
    assert xep_loai(4.9) == "Yeu"


def test_doc_sinh_vien():
    duong_dan = os.path.join(os.path.dirname(__file__), "..", "data", "sinhvien.csv")
    danh_sach = doc_sinh_vien(duong_dan)
    assert len(danh_sach) == 5
    assert danh_sach[0] == ["SV01", "Nguyen An", 7.75, "Kha"]
    assert danh_sach[2][3] == "Gioi"


def test_tao_noi_dung():
    noi_dung = tao_noi_dung([["SV01", "Nguyen An", 7.75, "Kha"]])
    assert "SV01 Nguyen An 7.75 Kha" in noi_dung
    assert "Sinh vien co diem cao nhat:" in noi_dung


if __name__ == "__main__":
    test_tinh_diem_tb()
    test_xep_loai()
    test_doc_sinh_vien()
    test_tao_noi_dung()
    print("All tests passed!")
