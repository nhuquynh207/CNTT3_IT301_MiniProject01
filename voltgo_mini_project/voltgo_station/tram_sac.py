from collections import deque
from ctdl import LinkedQueue


def chuan_hoa_bien_so(bien_so_text):
    text = bien_so_text.strip().upper()
    if len(text) != 10:
        raise ValueError("Biển số không hợp lệ")
    if not (text[0:2].isdigit() and text[2].isalpha() and text[3] == "-"
            and text[4:7].isdigit() and text[7] == "." and text[8:10].isdigit()):
        raise ValueError("Biển số không hợp lệ")
    return text


class TramSac:
    def __init__(self):
        self.uu_tien = LinkedQueue()
        self.thuong = LinkedQueue()
        self.dem_uu_tien = 0
        self.gan_day = deque(maxlen=5)

    def _da_ton_tai(self, bien_so):
        return bien_so in self.uu_tien.to_list() or bien_so in self.thuong.to_list()

    def xe_den(self, bien_so_text, pin_text):
        bien_so = chuan_hoa_bien_so(bien_so_text)
        try:
            pin = int(str(pin_text).strip())
        except ValueError:
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")
        if pin < 0 or pin > 100:
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")
        if self._da_ton_tai(bien_so):
            raise ValueError("Xe đã có trong hàng chờ")
        if pin < 20:
            self.uu_tien.enqueue(bien_so)
            return ("uu_tien", bien_so)
        self.thuong.enqueue(bien_so)
        return ("thuong", bien_so)

    def goi_xe(self):
        if self.uu_tien.is_empty() and self.thuong.is_empty():
            return None
        if (self.dem_uu_tien >= 3 and not self.thuong.is_empty()) or self.uu_tien.is_empty():
            xe = self.thuong.dequeue()
            self.dem_uu_tien = 0
        else:
            xe = self.uu_tien.dequeue()
            self.dem_uu_tien += 1
        self.gan_day.append(xe)
        return xe

    def roi_hang(self, bien_so_text):
        bien_so = chuan_hoa_bien_so(bien_so_text)
        if self.uu_tien.roi_hang(bien_so):
            return True
        return self.thuong.roi_hang(bien_so)

    def so_xe_cho(self):
        return (self.uu_tien.size(), self.thuong.size())