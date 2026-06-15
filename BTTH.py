students = [
    {"ma": "SV001", "ten": "Nguyen Van A", "toan": 8.5, "ly": 7.0, "hoa": 9.0},
    {"ma": "SV002", "ten": "Tran Thi B",   "toan": 4.0, "ly": 5.5, "hoa": 5.0},
    {"ma": "SV003", "ten": "Le Van C",      "toan": 9.5, "ly": 9.0, "hoa": 8.5}
]


def calculate_average(sv):
    return (sv["toan"] + sv["ly"] + sv["hoa"]) / 3


def get_rank(dtb):
    if dtb >= 8.0:
        return "Gioi"
    elif dtb >= 7.0:
        return "Kha"
    elif dtb >= 5.0:
        return "Trung binh"
    else:
        return "Yeu"


def find_student(students, ma):
    ma = ma.strip().upper()
    for i in range(len(students)):
        if students[i]["ma"] == ma:
            return i
    return -1


# Hàm phụ trợ: Kiểm tra điểm hợp lệ (0 đến 10)
def validate_score(diem_str):
    if not diem_str.replace(".", "", 1).isdigit():
        return False
    diem = float(diem_str)
    return 0 <= diem <= 10


def display_students(students):
    if len(students) == 0:
        print("Danh sach sinh vien hien dang trong.")
        return

    print("\n--- DANH SACH SINH VIEN ---")
    for i in range(len(students)):
        sv = students[i]
        dtb = calculate_average(sv)
        xep_loai = get_rank(dtb)
        print(f"{i + 1}. [{sv['ma']}] {sv['ten']} | Toan: {sv['toan']} | Ly: {sv['ly']} | Hoa: {sv['hoa']} | DTB: {dtb:.2f} | {xep_loai}")


def add_student(students):
    print("\n--- TIEP NHAN SINH VIEN MOI ---")

    ma = input("Nhap ma sinh vien: ").strip().upper()
    if len(ma) == 0:
        print("Ma sinh vien khong duoc de trong!")
        return
    if find_student(students, ma) != -1:
        print("Ma sinh vien da ton tai!")
        return

    ten = input("Nhap ho va ten: ").strip().title()
    if len(ten) == 0:
        print("Ten sinh vien khong duoc de trong!")
        return

    toan_str = input("Nhap diem Toan: ").strip()
    if not validate_score(toan_str):
        print("Diem Toan khong hop le!")
        return

    ly_str = input("Nhap diem Ly: ").strip()
    if not validate_score(ly_str):
        print("Diem Ly khong hop le!")
        return

    hoa_str = input("Nhap diem Hoa: ").strip()
    if not validate_score(hoa_str):
        print("Diem Hoa khong hop le!")
        return

    sv_moi = {
        "ma": ma,
        "ten": ten,
        "toan": float(toan_str),
        "ly": float(ly_str),
        "hoa": float(hoa_str)
    }
    students.append(sv_moi)

    dtb = calculate_average(sv_moi)
    xep_loai = get_rank(dtb)
    print(f"Them sinh vien thanh cong! DTB: {dtb:.2f} - {xep_loai}")


def update_scores(students):
    print("\n--- CAP NHAT KET QUA HOC TAP ---")

    ma = input("Nhap ma sinh vien can cap nhat: ").strip().upper()
    vi_tri = find_student(students, ma)

    if vi_tri == -1:
        print(f"Khong tim thay sinh vien mang ma {ma}!")
        return

    sv = students[vi_tri]
    print(f"Tim thay: {sv['ten']}")

    toan_str = input("Nhap diem Toan moi: ").strip()
    if not validate_score(toan_str):
        print("Diem Toan khong hop le!")
        return

    ly_str = input("Nhap diem Ly moi: ").strip()
    if not validate_score(ly_str):
        print("Diem Ly khong hop le!")
        return

    hoa_str = input("Nhap diem Hoa moi: ").strip()
    if not validate_score(hoa_str):
        print("Diem Hoa khong hop le!")
        return

    sv["toan"] = float(toan_str)
    sv["ly"] = float(ly_str)
    sv["hoa"] = float(hoa_str)

    dtb = calculate_average(sv)
    xep_loai = get_rank(dtb)
    print(f"Cap nhat thanh cong! DTB moi: {dtb:.2f} - {xep_loai}")


def delete_student(students):
    print("\n--- XOA SINH VIEN ---")

    ma = input("Nhap ma sinh vien can xoa: ").strip().upper()
    vi_tri = find_student(students, ma)

    if vi_tri == -1:
        print(f"Khong tim thay sinh vien mang ma {ma}!")
        return

    sv = students[vi_tri]
    xac_nhan = input(f"Ban co chac muon xoa sinh vien {sv['ten']}? (co/khong): ").strip().lower()

    if xac_nhan == "co":
        students.pop(vi_tri)
        print(f"Da xoa sinh vien {ma} thanh cong!")
    else:
        print("Huy bo thao tac xoa.")


def search_student(students):
    print("\n--- TIM KIEM SINH VIEN ---")
    print("1. Tim theo ma sinh vien")
    print("2. Tim gan dung theo ten")

    chon = input("Nhap lua chon: ").strip()

    if chon == "1":
        ma = input("Nhap ma sinh vien: ").strip().upper()
        vi_tri = find_student(students, ma)
        if vi_tri == -1:
            print(f"Khong tim thay sinh vien mang ma {ma}!")
        else:
            sv = students[vi_tri]
            dtb = calculate_average(sv)
            xep_loai = get_rank(dtb)
            print(f"[{sv['ma']}] {sv['ten']} | Toan: {sv['toan']} | Ly: {sv['ly']} | Hoa: {sv['hoa']} | DTB: {dtb:.2f} | {xep_loai}")

    elif chon == "2":
        tu_khoa = input("Nhap ten can tim: ").strip().lower()
        ket_qua = []
        for sv in students:
            if tu_khoa in sv["ten"].lower():
                ket_qua.append(sv)

        if len(ket_qua) == 0:
            print("Khong tim thay sinh vien phu hop!")
        else:
            print(f"Tim thay {len(ket_qua)} sinh vien:")
            for sv in ket_qua:
                dtb = calculate_average(sv)
                xep_loai = get_rank(dtb)
                print(f"[{sv['ma']}] {sv['ten']} | DTB: {dtb:.2f} | {xep_loai}")
    else:
        print("Lua chon khong hop le!")


def statistics(students):
    if len(students) == 0:
        print("Danh sach sinh vien hien dang trong.")
        return

    gioi = kha = trung_binh = yeu = 0

    for sv in students:
        xep_loai = get_rank(calculate_average(sv))
        if xep_loai == "Gioi":
            gioi += 1
        elif xep_loai == "Kha":
            kha += 1
        elif xep_loai == "Trung binh":
            trung_binh += 1
        else:
            yeu += 1

    print("\n--- THONG KE HOC LUC ---")
    print(f"Gioi: {gioi} sinh vien")
    print(f"Kha: {kha} sinh vien")
    print(f"Trung binh: {trung_binh} sinh vien")
    print(f"Yeu: {yeu} sinh vien")
    print(f"Tong: {len(students)} sinh vien")


def main():
    while True:
        print("\n===== HE THONG QUAN LY SINH VIEN RIKKEI =====")
        print("1. Hien thi danh sach sinh vien")
        print("2. Tiep nhan sinh vien moi")
        print("3. Cap nhat ket qua hoc tap")
        print("4. Xoa sinh vien")
        print("5. Tim kiem sinh vien")
        print("6. Thong ke diem TB")
        print("7. Thoat")
        print("=============================================")

        lua_chon = input("Nhap lua chon: ").strip()

        if lua_chon == "1":
            display_students(students)
        elif lua_chon == "2":
            add_student(students)
        elif lua_chon == "3":
            update_scores(students)
        elif lua_chon == "4":
            delete_student(students)
        elif lua_chon == "5":
            search_student(students)
        elif lua_chon == "6":
            statistics(students)
        elif lua_chon == "8":
            print("Cam on ban da su dung chuong trinh!")
            break
        else:
            print("Lua chon khong hop le, vui long nhap so tu 1-8!")


main()