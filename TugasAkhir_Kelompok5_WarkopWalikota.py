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
        
    

      
  
  
