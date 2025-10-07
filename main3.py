# a = 10, a adalah variabel dengan nilai 10

# tipe data apa aja yang ada di python
# pertama : tipe data angka satuan(integer)
# boleh menggunakan angka selain satu ,pokoknya tidak berkoma

data_integer = 115
print("data : ", data_integer)
print("- bertipe : ", type(data_integer))

# kedua : tipe data angka dengan koma(float)
data_float = 1.5
print("data : ", data_float)
print("- bertipe : ", type(data_float))

# ketiga : tipe data kumpulan karakter (string)
data_string = "yulida 15"
print("data : ", data_string)
print("- bertipe : ", type(data_string))

# keempat : tipe data biner true/false(boolean)
data_bool = "false"
print("data : ", data_bool)
print("- bertipe : ", type(data_bool))


## tipe data khusus

# bilangan kompleks
data_complex = complex(5,6)
print("data : ", data_complex)
print("- bertipe : ", type(data_complex))

# tipe data dari bahasa c

from ctypes import c_double ,c_char ,c_long

data_c_double = c_double(10.5)
print("data : ", data_c_double)
print("- bertipe : ", type(data_c_double))
