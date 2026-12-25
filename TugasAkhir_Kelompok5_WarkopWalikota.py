# Tugas Akhir Daspro - Kelompok 5
# Kasir Warkop Walikota
# Ketua     : Ardika - 266250093
# Anggota 1 : Ardika - 266250093 [AA0088AR]
# Anggota 2 : Fatir - 266250071 [AF0088FT]
# Anggota 3 : Andra - 266250088 [AA0088AN]
# Anggota 4 : Fardhan - 266250092 [AF0088FD]

Ardika Menambahkan Identitas Kelompok Dan Data Menu
# Data Di Pakai Buat Voucher
NAMA_KETUA = "Andra"
NIM_KETUA = "266250088"

kode_menu = ["1", "2", "3", "4"]
nama_menu = ["Kopi Susu Gula Aren", "Es Teh Tarik", "Pisang Epe Cokelat Keju", "Jalangkote (isi 3)"]
kategori_menu = ["Minuman Dingin", "Minuman Dingin", "Makanan", "Makanan"]
harga_menu = [15000, 12000, 18000, 10000]
stok_menu = [10, 8, 5, 12]

Ardika Membuat Fungsi Cek Stock
def ardika_cek_stok();
    print("\n" + "=" * 36)
    print("STOK MENU".center(36))
    print("=" * 36)
    print(f"{'No':<4}{'Nama Menu':<26}{'Stok':>6}")
    print("-" * 36)
    for ardika_i in range(4):
        print(f"{kode_menu[ardika_i]:<4}{nama_menu[ardika_i]:<26}{stok_menu[ardika_i]:>6}")
    print("=" * 36)


Ardika Membuat Fungsi Isi Stock
def ardika_isi_stok():
    ardika_cek_stok()
    ardika_kode = input("Isi stok menu nomor : ")
    if ardika_kode not in kode_menu:
        print("Menu tidak ada")
        return
    ardika_tambah = input("Tambah berapa porsi : ")
    if ardika_tambah.isdigit():
        ardika_no = kode_menu.index(ardika_kode)
        stok_menu[ardika_no] = stok_menu[ardika_no] + int(ardika_tambah)
        print("Stok berhasil ditambah")
    else:
        print("Harus angka")


Ardika Menampilkan Fungsi Daftar Menu Pesanan
def ardika_proses_pesanan():
    ardika_pesan = [0, 0, 0, 0]
    
    while True:
        print("\n" + "=" * 46)
        print("DAFTAR MENU".center(46))
        print("=" * 46)
        print(f"{'No':<4}{'Nama Menu':<26}{'Harga':<10}{'Stok':>6}")
        print("-" * 46)
        for ardika_i in range(4):
            ardika_sisa = stok_menu[ardika_i] - ardika_pesan[ardika_i]
            ardika_harga = "Rp" + str(harga_menu[ardika_i])
            print(f"{kode_menu[ardika_i]:<4}{nama_menu[ardika_i]:<26}{ardika_harga:<10}{ardika_sisa:>6}")
        print("-" * 46)
        print("0   Selesai")
        

Ardika Menambahkan Fungsi Validasi dan Pengurangan Stok
        ardika_kode = input("Pilih menu : ")
        if ardika_kode == "0":
            break
        if ardika_kode not in kode_menu:
            print("Menu tidak ada")
            continue
            
        ardika_no = kode_menu.index(ardika_kode)
        ardika_sisa = stok_menu[ardika_no] - ardika_pesan[ardika_no]
        if ardika_sisa == 0:
            print("Maaf, menu sudah habis")
            continue
            
        ardika_porsi = input("Jumlah porsi : ")
        if not ardika_porsi.isdigit():
            print("Harus angka")
        elif int(ardika_porsi) > ardika_sisa:
            print("Stok tidak cukup, sisa", ardika_sisa)
        else:
            ardika_pesan[ardika_no] = ardika_pesan[ardika_no] + int(ardika_porsi)
    
     if sum(ardika_pesan) == 0:
         return ardika_pesan
         
     ardika_yakin = input("Konfirmasi pesanan? (y/n) : ")
     if ardika_yakin.lower() != "y":
         return [0, 0, 0, 0]
         
     for ardika_i in range(4):
         stok_menu[ardika_i] = stok_menu[ardika_i] - ardika_pesan[ardika_i]
    return ardika_pesan
         

Fathir Menambahkan Fungsi Diskon dan Biaya Admin
def fatir_hitung_diskon_biaya(fatir_pesan, fatir_voucher):
    fatir_subtotal = 0
    fatir_minuman = 0
    fatir_gelas = 0
    for fatir_i in range(4):
        fatir_harga = harga_menu[fatir_i] * fatir_pesan[fatir_i]
        fatir_subtotal = fatir_subtotal + fatir_harga
        if kategori_menu[fatir_i] == "Minuman Dingin":
            fatir_minuman = fatir_minuman + fatir_harga
            fatir_gelas = fatir_gelas + fatir_pesan[fatir_i]

Fathir Menambahkan Fitur Diskon 15% Kalau Lebih Dari 3 Gelas
 fatir_diskon = 0
    if fatir_gelas >= 3:
        fatir_diskon = fatir_minuman * 15 // 100

Fathir Menambahkan Biaya Admin Kalau Total Di Bawah 50 Ribu
  fatir_total = fatir_subtotal - fatir_diskon - fatir_voucher
  fatir_admin = 0
  if fatir_total < 50000:
      fatir_admin = 2500
  fatir_total = fatir_total + fatir_admin

  return [fatir_subtotal, fatir_diskon, fatir_admin, fatir_total]


Andra Membuat Fungsi Cek Panjang Voucher
def andra_cek_voucher(andra_kode, andra_pelanggan):
    if len(andra_kode) != 8:
        return False

Andra Menambah Fungsi Cek Inisial Voucher
  andra_inisial = NAMA_KETUA[0].upper() + andra_pelanggan[0].upper()
  if andra_kode[0:2] != andra_inisial:
      return False

Andra Menambahkan Cek Nim Voucher
 if andra_kode[2:6] != NIM_KETUA[-4:]:
        return False

    return True

Fardhan Membuat Cetak Struk
def fardhan_cetak_struk(fardhan_tanggal, fardhan_nama, fardhan_pesan, fardhan_hasil, fardhan_voucher):
    fardhan_struk = "\n" + "=" * 46 + "\n"
    fardhan_struk += "WARKOP WALIKOTA PALU".center(46) + "\n"
    fardhan_struk += "=" * 46 + "\n"
    fardhan_struk += "Tanggal   : " + fardhan_tanggal + "\n"
    fardhan_struk += "Pelanggan : " + fardhan_nama + "\n"
    fardhan_struk += "-" * 46 + "\n"
    fardhan_struk += f"{'Menu':<26}{'Qty':>5}{'Jumlah':>15}\n"
    fardhan_struk += "-" * 46 + "\n"
    
    for fardhan_i in range(4):
        if fardhan_pesan[fardhan_i] > 0:
            fardhan_harga = "Rp" + str(harga_menu[fardhan_i] * fardhan_pesan[fardhan_i])
            fardhan_struk += f"{nama_menu[fardhan_i]:<26}{fardhan_pesan[fardhan_i]:>5}{fardhan_harga:>15}\n"
 
    fardhan_struk += "-" * 46 + "\n"
    fardhan_label = ["Subtotal", "Diskon", "Voucher", "Biaya Admin", "TOTAL BAYAR"]
    fardhan_nilai = [fardhan_hasil[0], fardhan_hasil[1], fardhan_voucher, fardhan_hasil[2], fardhan_hasil[3]]
    for fardhan_i in range(5):
        if fardhan_i == 4:
            fardhan_struk += "-" * 46 + "\n"
        fardhan_rupiah = "Rp" + str(fardhan_nilai[fardhan_i])
        fardhan_struk += f"{fardhan_label[fardhan_i]:<31}{fardhan_rupiah:>15}\n"
    fardhan_struk += "=" * 46 + "\n"
    print(fardhan_struk)


Fardhan Membuat Fungsi Menyimpan Transaksi Ke File
    fardhan_file = open(FILE_LAPORAN, "a")
    fardhan_file.write(fardhan_struk)
    fardhan_file.write("DATA|" + fardhan_tanggal + "|" + str(fardhan_hasil[3]) + "\n")
    fardhan_file.close()

Fardhan Membuat Fungsi Tutup Kasir
def fardhan_tutup_kasir(fardhan_tanggal):
    fardhan_file = open(FILE_LAPORAN, "a")
    fardhan_file.close()
    fardhan_total = 0
    
    fardhan_file = open(FILE_LAPORAN, "r")
    for fardhan_baris in fardhan_file:
        fardhan_data = fardhan_baris.strip().split("|")
        if fardhan_data[0] == "DATA" and fardhan_data[1] == fardhan_tanggal:
            fardhan_total = fardhan_total + int(fardhan_data[2])
    fardhan_file.close()
    
    print("\n=== TUTUP KASIR ===")
    print("Total Pendapatan Harian : Rp" + str(fardhan_total))


Andra Membuat Program Utama
print("KASIR WARKOP WALIKOTA")
tanggal = input("Tanggal hari ini : ")

while True:
    print("\n1. Transaksi Baru")
    print("2. Cek Stok")
    print("3. Isi Stok")
    print("4. TUTUP KASIR")
    pilihan = input("Pilih : ")
    
    if pilihan == "1":
        nama = input("Nama pelanggan : ")
        while nama == "":
            nama = input("Nama tidak boleh kosong : ")
            
        pesanan = ardika_proses_pesanan()
        if sum(pesanan) == 0:
            print("Transaksi batal")
            continue
            
        voucher = 0
        kode = input("Kode voucher (enter kalau tidak ada) : ")
        while kode != "":
            if andra_cek_voucher(kode, nama):
                voucher = 5000
                print("Voucher berhasil dipakai")
                break
            print("Voucher salah")
            kode = input("Kode voucher (enter kalau tidak ada) : ")
            
        hasil = fatir_hitung_diskon_biaya(pesanan, voucher)
        fardhan_cetak_struk(tanggal, nama, pesanan, hasil, voucher)
        
    elif pilihan == "2":
        ardika_cek_stok()
    elif pilihan == "3":
        ardika_isi_stock()
    elif pilihan == "4":
        fardhan_tutup_kasir(tanggal)
        break
    else:
        print("Pilihan salah")
    
    
        
    
         


        

    


        
    

      
  
  
