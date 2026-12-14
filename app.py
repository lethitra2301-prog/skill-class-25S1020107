HOC_PHI = 80000

lop = [
    {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
    {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
    {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]


def _tim_lop(ma_lop):
    for item in lop:
        if item["ma"] == ma_lop:
            return item
    return None


def dang_ky(ma_lop, ma_sv):
    if not ma_lop or not ma_sv:
        return False
    target = _tim_lop(ma_lop)
    if target is None:
        return False
    if len(target["ds_sv"]) >= target["si_so"]:
        return False
    if ma_sv in target["ds_sv"]:
        return False
    target["ds_sv"].append(ma_sv)
    return True


def xem_lop():
    tong_sv = 0
    for item in lop:
        so_sv = len(item["ds_sv"])
        si_so = item["si_so"]
        tong_sv += so_sv
        print(
            f"Mã lớp: {item['ma']} | Tên lớp: {item['ten']} | "
            f"Đã đăng ký: {so_sv} | Sĩ số: {si_so}"
        )
    return tong_sv * HOC_PHI


def chuyen_lop(ma_sv, lop_cu, lop_moi):
    if not ma_sv or not lop_cu or not lop_moi:
        return False
    if lop_cu == lop_moi:
        return False

    cu = _tim_lop(lop_cu)
    moi = _tim_lop(lop_moi)
    if cu is None or moi is None:
        return False
    if ma_sv not in cu["ds_sv"]:
        return False
    if len(moi["ds_sv"]) >= moi["si_so"]:
        return False
    if ma_sv in moi["ds_sv"]:
        return False

    cu["ds_sv"].remove(ma_sv)
    moi["ds_sv"].append(ma_sv)
    return True


if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")
