# PERCOBAAN
# program 12.1 Pengenalan Fungsi 
def hello_world():
    # menampilkan pesan ke layar
    print("hello world")
    print("Kepada Choi San")
    print("Dan juga kepada Jung Wooyoung")

# Memanggil fungsi
hello_world()

# program 12.2 Fungsi dengan Argumen
# def nama_fungsi (argumen)
#   Badan fungsi

def hello_world (nama) :
    # fungsi hello world menerima
    print(f"Selamat Datang di Dunia, {nama}")

hello_world("Ryul")

def tambah (angka_1, angka_2) :
    # fungsi tambah
    hasil = angka_1 + angka_2
    print(f"{angka_1} + {angka_2} = {hasil}")

tambah (2,10) 

def say_hi (list_peserta) :
    #fungsi say hi
    data_peserta = list_peserta.copy()
    for peserta in data_peserta :
        print(f"Selamat Datang {peserta}")

kumpulan_mahasiswa = ["Mingyu", "Wonwoo","Jeonghan"]   
say_hi(kumpulan_mahasiswa)  

# program 12.3 Fungsi dengan return 
# template fungsi kembalian 
# def nama_fungsi(argumen): 
#     badan fungsi 
#     return output 

# fungsi kuadrat
def kuadrat(input_angka) :
    output_kuadrat = input_angka ** 2
    return output_kuadrat

y = kuadrat (5)
print (y)

print (kuadrat(6))

z= 10 + kuadrat (7)
print (z)

def fungsi_tambah(angka_1, angka_2) :
    # fungsi return dengan multi input
    return angka_1 + angka_2

a = fungsi_tambah(20,5)
print (a)

def operasi_matematika (angka_pertama, angka_kedua) : 
 
   tambah = angka_pertama + angka_kedua
   kurang = angka_pertama - angka_kedua 
   kali = angka_pertama * angka_kedua
   bagi = angka_pertama / angka_kedua 
 
   return tambah,kurang,kali,bagi 
 
k,l,m,n = operasi_matematika(10,5) 
 
print(f"Hasil tambah = {k}") 
print(f"Hasil kurang = {l}") 
print(f"Hasil kali = {m}") 
print(f"Hasil bagi = {n}")

# program 12.4 Default Argumen Fungsi 
# Default argument 
 
# def fungsi(argument): 
# def fungsi(argument = nilai default): 
 
# contoh 1

def say_hello (nama = "Mingi") :
    print(f"Hello {nama}")

say_hello("ucup")
say_hello()

# contoh 2
def sapa_dia (nama, pesan = "Apa Kabar??") :
    # fungsi dengan  satu input biasa, dan satu default arg 
    print(f"hai {nama}, {pesan}")

sapa_dia ("Yunho" , "Selamat Pagi")
sapa_dia ("Jongho")    

# contoh 3
def hitung_pangkat(angka, pangkat) :
    hasil = angka ** pangkat
    return hasil
print(hitung_pangkat (5,3))

hasil = hitung_pangkat (pangkat = 3, angka = 7)
print(hasil)

# contoh 4
def faktorial (input_1=1,input_2=2,input_3=3,input_4=4): 
  hasil = input_1 * input_2 * input_3 * input_4 
  return hasil 
 
print(faktorial()) 
print(faktorial(input_3 = 10)) 



# LATIHAN FUNGSI

# a. Fungsi untuk menghitung Luas Persegi Panjang
def luas_persegi_panjang(panjang, lebar):
    return panjang * lebar

panjang = float(input("Masukkan Panjang Persegi Panjang :"))
lebar  = float(input("Masukkan Lebar Persegi Panjang :" ))

print(f"Luas Persegi Panjang Adalah : {luas_persegi_panjang(panjang,lebar)}")

# b. Fungsi untuk menghitung Volume Persegi Panjang (Balok)
def volume_persegi_panjang(panjang, lebar, tinggi):
     return panjang * lebar * tinggi

panjang = float(input("Masukkan Panjang Balok :"))
lebar = float(input("Masukkan Lebar Balok :"))
tinggi = float(input("Masukkan Tinggi Balok :"))

print(f"Volume Balok Adalah : {volume_persegi_panjang(panjang, lebar, tinggi)}")

 # c. Fungsi untuk menghitung Luas Lingkaran
def luas_lingkaran(r):
    phi= 3.14
    return phi * (r ** 2)

jari_jari = float(input("Masukkan Jari-Jari Lingkaran :"))

print(f"Luas Lingkaran Adalah :{luas_lingkaran(jari_jari)}")

 # d. Fungsi untuk menghitung Volume Bola
def volume_bola(r):
    phi = 3.14
    return (4/3) * phi * (r ** 3)

jari_jari = float(input("Masukkan Jari-Jari Bola :"))

print(f"Volume Bola Adalah :{volume_bola(jari_jari):.2f}")


