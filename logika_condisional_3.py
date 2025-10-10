# syarat umtuk mengikuti perlombaan futsal:
# 1. setiap anggpta harus memiliki  umur yang sama
# 2. jumlah umur total anggota tim tidalk boleh melebihi 95

# tim dengan jumlah anggota 5 kemudian umur setiap anggotanya 17

jumlah_anggota = int(input("masukkan jumlah anggota : "))
umur_setiap_anggota = int(input("maasukkan umur setiap anggota :"))
total_umur = jumlah_anggota*umur_setiap_anggota

if total_umur <= 95:
    print("tim ini boleh mengikuti lomba")

else:
    print("tim ini tidak boleh mengikuti lomba ")