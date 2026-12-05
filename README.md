# Quan ly diem bang Python

Bai thuc hanh mon: Linux va lap trinh ma nguon mo.

## Thong tin sinh vien

- Ho ten: Hạng A Vinh
- Ma sinh vien: 2400166
- Lop: K4818 - CNTT1

## Cau truc du an

```
QuanLyDiem_Python/
|-- data/
|   `-- sinhvien.csv
|-- src/
|   `-- main.py
|-- tests/
|   `-- test_main.py
|-- result/
|   `-- ketqua.txt
|-- README.md
|-- LICENSE
`-- .gitignore
```

## Chuc nang

- Doc du lieu sinh vien tu `data/sinhvien.csv`.
- Tinh diem trung binh: `(diem_python + diem_cSDL) / 2`.
- Xep loai: Gioi (>= 8), Kha (>= 6.5), Trung binh (>= 5), Yeu (< 5).
- In danh sach va tim sinh vien co diem trung binh cao nhat.
- Luu ket qua vao `result/ketqua.txt`.

## Cach chay

Tu thu muc goc du an:

```bash
python3 src/main.py
python3 tests/test_main.py
```

## Lenh Git da su dung

```bash
git init
git status
git add .
git commit -m "Them cau truc du an va chuong trinh quan ly diem"
git log --oneline
git push -u origin main
```

## Ket qua chay chuong trinh

```
DANH SACH SINH VIEN
SV01 Nguyen An 7.75 Kha
SV02 Tran Binh 6.75 Kha
SV03 Le Chi 9.25 Gioi
SV04 Pham Dung 5.5 Trung binh
SV05 Hoang Giang 4.5 Yeu

Sinh vien co diem cao nhat:
SV03 Le Chi 9.25
```

Noi dung tren cung duoc luu trong `result/ketqua.txt`.
Kiem tra: `python3 tests/test_main.py` -> `All tests passed!`

Repository: https://github.com/hangalenh96-ctrl/QuanLyDiem_Python
