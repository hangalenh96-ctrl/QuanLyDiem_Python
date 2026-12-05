import csv
import os

DUONG_DAN_CSV = os.path.join("data", "sinhvien.csv")
DUONG_DAN_KET_QUA = os.path.join("result", "ketqua.txt")


def tinh_diem_tb(diem1, diem2):
    return (diem1 + diem2) / 2


def xep_loai(diem_tb):
    if diem_tb >= 8:
        return "Gioi"
    elif diem_tb >= 6.5:
        return "Kha"
    elif diem_tb >= 5:
        return "Trung binh"
    else:
        return "Yeu"


def doc_sinh_vien(duong_dan=DUONG_DAN_CSV):
    danh_sach = []
    with open(duong_dan, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for dong in reader:
            ma = dong["ma_sv"]
            ten = dong["ho_ten"]
            diem1 = float(dong["diem_python"])
            diem2 = float(dong["diem_cSDL"])
            diem_tb = tinh_diem_tb(diem1, diem2)
            loai = xep_loai(diem_tb)
            danh_sach.append([ma, ten, diem_tb, loai])
    return danh_sach


def tao_noi_dung(danh_sach):
    dong = ["DANH SACH SINH VIEN"]
    for sv in danh_sach:
        dong.append("{} {} {} {}".format(sv[0], sv[1], round(sv[2], 2), sv[3]))

    if not danh_sach:
        return "\n".join(dong) + "\n"

    diem_cao_nhat = danh_sach[0]
    for sv in danh_sach:
        if sv[2] > diem_cao_nhat[2]:
            diem_cao_nhat = sv

    dong.append("")
    dong.append("Sinh vien co diem cao nhat:")
    dong.append("{} {} {}".format(
        diem_cao_nhat[0], diem_cao_nhat[1], round(diem_cao_nhat[2], 2)
    ))
    return "\n".join(dong) + "\n"


def luu_ket_qua(noi_dung, duong_dan=DUONG_DAN_KET_QUA):
    with open(duong_dan, "w", encoding="utf-8") as file:
        file.write(noi_dung)


def main():
    danh_sach = doc_sinh_vien()
    noi_dung = tao_noi_dung(danh_sach)
    print(noi_dung, end="")
    luu_ket_qua(noi_dung)


if __name__ == "__main__":
    main()
