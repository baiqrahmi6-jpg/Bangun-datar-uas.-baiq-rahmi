#Nama: Baiq Rahmi
#NPM: 250305025
#Kelas: 1B Pendidikan Informatika


print("~~~ Ini Adalah Aplikasi Bangun Datar ~~~")
print("Hallo Mahasiswa Hamzanwadi")

nama = input(" Silahkan masukkan nama anda: ")
print("Hallo Hayy", nama)

ulang = "yes"
while ulang == "yes":

    print("\n Mau Hitung Bangun Datar Apa:")
    print("1. Persegi")
    print("2. Persegi Panjang")
    print("3. Segitiga")
    print("4. Lingkaran")

    pilih = input(" Silahkan pilih (1-4): ")

    if pilih == "1":
        sisi = float(input("Masukkan sisi: "))
        luas = sisi * sisi
        keliling = 4 * sisi

    elif pilih == "2":
        panjang = float(input("Masukkan panjang: "))
        lebar = float(input("Masukkan lebar: "))
        luas = panjang * lebar
        keliling = 2 * (panjang + lebar)

    elif pilih == "3":
        alas = float(input("Masukkan alas: "))
        tinggi = float(input("Masukkan tinggi: "))
        luas = 0.5 * alas * tinggi
        keliling = 3 * alas

    elif pilih == "4":
        r = float(input("Masukkan jari-jari: "))
        pi = 3.14
        luas = pi * r * r
        keliling = 2 * pi * r

    else:
        print("Mohon maaf, pilihan anda tidak valid")
        continue

    print("\nHasilnya:")
    print("Luas =", luas)
    print("Keliling =", keliling)

    ulang = input("\nMau hitung lagi? (yes/no): ")

print("\nTerima kasih, sudah menggunakan aplikasi ini ")
