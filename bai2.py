tong_doanh_thu = 0
so_ngay_doanh_thu_cao = 0

for ngay in range(1, 8):

    doanh_thu = int(input(f"Nhập doanh thu ngày {ngay}: "))

    tong_doanh_thu = tong_doanh_thu + doanh_thu

    if doanh_thu >= 5000000:
        so_ngay_doanh_thu_cao = so_ngay_doanh_thu_cao + 1

doanh_thu_trung_binh = tong_doanh_thu / 7

print("Tổng doanh thu cả tuần:", tong_doanh_thu, "VND")
print("Doanh thu trung bình:", doanh_thu_trung_binh, "VND")
print("Số ngày đạt doanh thu cao:", so_ngay_doanh_thu_cao)