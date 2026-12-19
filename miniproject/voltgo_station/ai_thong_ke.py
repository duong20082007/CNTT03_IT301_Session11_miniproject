def ai_tong_kwh(ds_phien):
    """Yêu cầu gửi AI: tổng kWh của mọi phiên."""
    tong = 0
    for phien in ds_phien:
        tong += phien["kwh"]
    return tong

def ai_bo_phien_xong(ds_phien):
    """Yêu cầu gửi AI: trả về list các phiên chưa xong (trang_thai khác "xong"), giữ thứ tự,
    không làm thay đổi ds_phien."""
    for phien in ds_phien:
        if phien["trang_thai"] == "xong":
            ds_phien.remove(phien)
    return ds_phien

def ai_dem_luot(ds_bien_so):
    """Yêu cầu gửi AI: với mỗi biển số, đếm số lượt sạc; trả list (bien_so, so_luot) theo thứ tự
    xuất hiện đầu tiên."""
    ket_qua = []
    for bs in ds_bien_so:
        if bs not in [cap[0] for cap in ket_qua]:
            ket_qua.append((bs, ds_bien_so.count(bs)))
    return ket_qua

def bo_phien_xong(ds_phien):
    """Bản sửa của ai_bo_phien_xong: đúng yêu cầu, O(n), không sửa ds_phien."""
    return [phien for phien in ds_phien if phien["trang_thai"] != "xong"]
