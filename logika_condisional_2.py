# syarat mengambil mata kuliah basis data:
# 1.mendapatkan mata kuliah pemrograman dasar A 
# 2.memiliki kehadiran 100%

# nilai pemrograman dasar harus A
# nilai kehadiran 100%

nilai_MK_PD = "A"
kehadiran=80

# penggunaan operator AND
if nilai_MK_PD == "A" and kehadiran==100:
    print("Dapat mengambil MK basis data")
else:
    print("Tidak dapat mengambil MK basis data")

# penggunaan operator OR
if nilai_MK_PD == "A" or kehadiran==100:
    print("Dapat mengambil MK basis data")
else:
    print("Tidak dapat mengambil MK basis data")


