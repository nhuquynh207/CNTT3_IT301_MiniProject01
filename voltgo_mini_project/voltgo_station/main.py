from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het


def _noi_ds(ds):
    return ", ".join(ds) if ds else "trống"


def main():
    tram = TramSac()
    lich = LichSac()

    print("===== VOLTGO - QUẢN LÝ TRẠM SẠC =====")
    print("1. Xe đến trạm")
    print("2. Gọi xe vào trụ sạc")
    print("3. Xe rời hàng chờ")
    print("4. Xem hàng chờ")
    print("5. Đặt lịch sạc")
    print("6. Huỷ lịch sạc")
    print("7. Hoàn tác lịch")
    print("8. Làm lại lịch")
    print("9. Tính tiền sạc")
    print("10. Đo hiệu năng")
    print("0. Thoát")

    while True:
        chon = input("Chọn chức năng (0-10): ").strip()
        match chon:
            case "1":
                bien_so_text = input("Biển số: ")
                pin_text = input("Phần trăm pin: ")
                try:
                    loai, bien_so = tram.xe_den(bien_so_text, pin_text)
                    nhan = "ưu tiên" if loai == "uu_tien" else "thường"
                    print(f"Đã xếp {bien_so} vào hàng {nhan}.")
                except ValueError as e:
                    print(f"Lỗi: {e}")
            case "2":
                xe = tram.goi_xe()
                if xe is None:
                    print("Không có xe đang chờ.")
                else:
                    print(f"Mời xe {xe} vào trụ sạc.")
            case "3":
                bien_so_text = input("Biển số: ")
                try:
                    bien_so = chuan_hoa_bien_so(bien_so_text)
                    ok = tram.roi_hang(bien_so)
                    if ok:
                        print(f"Xe {bien_so} đã rời hàng chờ.")
                    else:
                        print("Lỗi: Không tìm thấy xe trong hàng chờ")
                except ValueError as e:
                    print(f"Lỗi: {e}")
            case "4":
                so_ut, so_th = tram.so_xe_cho()
                print(f"Ưu tiên ({so_ut}): {_noi_ds(tram.uu_tien.to_list())}")
                print(f"Thường ({so_th}): {_noi_ds(tram.thuong.to_list())}")
                print(f"Vừa gọi: {_noi_ds(list(tram.gan_day))}")
            case "5":
                bien_so_text = input("Biển số: ")
                try:
                    bien_so = chuan_hoa_bien_so(bien_so_text)
                    lich.dat_lich(bien_so)
                    print(f"Đã đặt lịch cho {bien_so}.")
                    print(f"Lịch sạc: {_noi_ds(lich.ds_lich)}")
                except ValueError as e:
                    print(f"Lỗi: {e}")
                    if str(e) not in ("Biển số không hợp lệ", "Xe đã có lịch sạc"):
                        print(f"Lịch sạc: {_noi_ds(lich.ds_lich)}")
            case "6":
                bien_so_text = input("Biển số: ")
                try:
                    bien_so = chuan_hoa_bien_so(bien_so_text)
                    ok = lich.huy_lich(bien_so)
                    if ok:
                        print(f"Đã huỷ lịch của {bien_so}.")
                    else:
                        print("Lỗi: Không có lịch của xe này")
                    print(f"Lịch sạc: {_noi_ds(lich.ds_lich)}")
                except ValueError as e:
                    print(f"Lỗi: {e}")
                    if str(e) not in ("Biển số không hợp lệ", "Xe đã có lịch sạc"):
                        print(f"Lịch sạc: {_noi_ds(lich.ds_lich)}")
            case "7":
                bien_so = lich.hoan_tac()
                if bien_so is None:
                    print("Không có thao tác để hoàn tác.")
                else:
                    print(f"Đã hoàn tác thao tác của {bien_so}.")
                print(f"Lịch sạc: {_noi_ds(lich.ds_lich)}")
            case "8":
                bien_so = lich.lam_lai()
                if bien_so is None:
                    print("Không có thao tác để làm lại.")
                else:
                    print(f"Đã làm lại thao tác của {bien_so}.")
                print(f"Lịch sạc: {_noi_ds(lich.ds_lich)}")
            case "9":
                so_kwh_text = input("Số kWh: ").strip()
                try:
                    k = int(so_kwh_text)
                    if k < 1 or k > 200:
                        raise ValueError()
                    print(f"Tiền sạc {k} kWh: {dinh_dang_tien(tien_sac(k))}đ")
                except ValueError:
                    print("Lỗi: Số kWh phải là số nguyên từ 1 đến 200")
            case "10":
                print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
                for n, ms_list, ms_linked, ms_deque in do_goi_het((20000, 40000, 80000)):
                    print(f"{n} | {ms_list} | {ms_linked} | {ms_deque}")
            case "0":
                print("Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
        print()


if __name__ == "__main__":
    main()