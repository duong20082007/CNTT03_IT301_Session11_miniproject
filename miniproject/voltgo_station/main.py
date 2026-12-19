from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het

def noi(ds):
    """Nối list biển số thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"

def main():
    """Vòng lặp menu: in MENU một lần, sau đó mỗi lượt hỏi "Chọn chức năng (0-10): ",
    làm chức năng tương ứng, in một dòng trống. Thông báo đúng từng chữ như mục 3.2 của tài liệu SRS.
    Không dừng vì lỗi ở bất kỳ thao tác nào."""
    tram = TramSac()
    lich = LichSac()
    print("""===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát""")

    while True:
        lua_chon = input("Chọn chức năng (0-10): ").strip()

        if lua_chon == "1":
            bien_so = input("Biển số xe: ")
            pin = input("Phần trăm pin: ")
            try:
                loai, bs = tram.xe_den(bien_so, pin)
                ten_hang = "ưu tiên" if loai == "uu_tien" else "thường"
                print(f"Đã xếp {bs} vào hàng {ten_hang}.")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif lua_chon == "2":
            bs = tram.goi_xe()
            if bs is None:
                print("Không có xe trong hàng chờ.")
            else:
                print(f"Mời xe {bs} vào trụ sạc.")

        elif lua_chon == "3":
            bien_so = input("Biển số xe rời hàng: ")
            try:
                bs = chuan_hoa_bien_so(bien_so)
                if tram.roi_hang(bs):
                    print(f"Xe {bs} đã rời hàng chờ.")
                else:
                    print(f"Không có xe {bs} trong hàng chờ.")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif lua_chon == "4":
            uu_tien = tram.hang_uu_tien.to_list()
            thuong = tram.hang_thuong.to_list()
            print(f"Ưu tiên ({len(uu_tien)}): {noi(uu_tien)}")
            print(f"Thường ({len(thuong)}): {noi(thuong)}")

        elif lua_chon == "5":
            bien_so = input("Biển số đặt lịch: ")
            try:
                bs = chuan_hoa_bien_so(bien_so)
                lich.dat_lich(bs)
                print(f"Đã đặt lịch cho {bs}.")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif lua_chon == "6":
            bien_so = input("Biển số huỷ lịch: ")
            try:
                bs = chuan_hoa_bien_so(bien_so)
                if lich.huy_lich(bs):
                    print(f"Đã huỷ lịch của {bs}.")
                else:
                    print(f"Không có lịch sạc của {bs}.")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif lua_chon == "7":
            bs = lich.hoan_tac()
            if bs is None:
                print("Không có thao tác để hoàn tác.")
            else:
                print(f"Đã hoàn tác thao tác của {bs}.")
            print(f"Lịch sạc: {noi(lich.ds_lich)}")

        elif lua_chon == "8":
            bs = lich.lam_lai()
            if bs is None:
                print("Không có thao tác để làm lại.")
            else:
                print(f"Đã làm lại thao tác của {bs}.")
            print(f"Lịch sạc: {noi(lich.ds_lich)}")

        elif lua_chon == "9":
            kwh_text = input("Số kWh: ").strip()
            if not kwh_text.isdigit():
                print("Lỗi: Số kWh phải là số nguyên >= 0.")
            else:
                kwh = int(kwh_text)
                print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(tien_sac(kwh))}")

        elif lua_chon == "10":
            cac_n = [1000, 2000, 4000, 8000]
            print(f"{'n':>8} | {'list (ms)':>10} | {'linked (ms)':>12} | {'deque (ms)':>10}")
            for n, ms_list, ms_linked, ms_deque in do_goi_het(cac_n):
                print(f"{n:>8} | {ms_list:>10.1f} | {ms_linked:>12.1f} | {ms_deque:>10.1f}")

        elif lua_chon == "0":
            print("Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")

        print()

if __name__ == "__main__":
    main()
