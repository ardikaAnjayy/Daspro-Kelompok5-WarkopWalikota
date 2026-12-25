# Kasir Warkop Walikota

Tugas Akhir Mata Kuliah Dasar Pemrograman (Daspro), **Kelompok 5**.

Program kasir berbasis terminal (CLI) dengan Python murni, tanpa library eksternal. Program melayani transaksi berulang dalam satu shift, memantau stok, memvalidasi voucher, menghitung diskon dan biaya admin, mencetak struk, serta merekap pendapatan harian ke file `.txt`.

## Anggota Kelompok

| Nama | NIM | Peran |
|---|---|---|
| Ardika (Ketua) | 266250093 | Anggota 1, menu dan stok |
| Fatir | 266250071 | Anggota 2, diskon dan biaya |
| Andra | 266250088 | Anggota 3, validasi voucher |
| Fardhan | 266250092 | Anggota 4, struk dan laporan |

## Pembagian Tugas

| Pembuat | Fungsi | Tugas |
|---|---|---|
| Ardika | `ardika_cek_stok` | Menampilkan stok semua menu |
| Ardika | `ardika_isi_stok` | Menambah stok menu |
| Ardika | `ardika_proses_pesanan` | Input pesanan, validasi stok, dan mengurangi stok setelah dikonfirmasi |
| Fatir | `fatir_hitung_diskon_biaya` | Menghitung subtotal, diskon, biaya admin, dan total bayar |
| Andra | `andra_cek_voucher` | Memeriksa kode voucher, hasilnya `True` atau `False` |
| Fardhan | `fardhan_cetak_struk` | Mencetak struk dan menyimpannya ke file laporan |
| Fardhan | `fardhan_tutup_kasir` | Membaca file laporan dan menampilkan total pendapatan harian |

## Daftar Menu

| Kode | Nama Menu | Kategori | Harga | Stok Awal |
|---|---|---|---|---|
| 1 | Kopi Susu Gula Aren | Minuman Dingin | Rp15.000 | 10 |
| 2 | Es Teh Tarik | Minuman Dingin | Rp12.000 | 8 |
| 3 | Pisang Epe Cokelat Keju | Makanan | Rp18.000 | 5 |
| 4 | Jalangkote (isi 3) | Makanan | Rp10.000 | 12 |

## Aturan Bisnis (Kelompok 5)

- **Diskon:** 15% dari total harga minuman jika jumlah minuman lebih dari 3 gelas.
- **Biaya admin:** Rp2.500 jika total setelah diskon dan voucher di bawah Rp50.000.
- **Voucher:** potongan Rp5.000. Panjang kode 8 karakter, dengan susunan:
  - karakter 1: inisial ketua (`A`)
  - karakter 2: inisial pelanggan (huruf kapital)
  - karakter 3–6: 4 digit terakhir NIM ketua (`0088`)
  - karakter 7–8: bebas

  Contoh untuk pelanggan bernama Ardika: `AA0088AR`

## Cara Menjalankan

1. Pastikan Python 3 sudah terpasang.
2. Unduh atau clone repositori ini.
3. Buka terminal di folder repositori, lalu jalankan:

   ```bash
   python TugasAkhir_Kelompok5_WarkopWalikota.py
   ```

   Di macOS atau Linux, gunakan `python3` jika perintah `python` tidak dikenali.

## Cara Menggunakan

1. Masukkan tanggal hari ini, misalnya `25-12-2026`.
2. Pilih menu utama:

   | Pilihan | Fungsi |
   |---|---|
   | 1 | Transaksi baru |
   | 2 | Cek stok |
   | 3 | Isi stok |
   | 4 | Tutup kasir (program selesai) |

3. Untuk transaksi baru:
   - Isi nama pelanggan.
   - Pilih nomor menu dan jumlah porsi, lalu ketik `0` jika selesai.
   - Ketik `y` untuk konfirmasi pesanan.
   - Masukkan kode voucher, atau tekan Enter jika tidak ada.
   - Struk tampil di layar dan tersimpan otomatis.

## File Laporan

Transaksi disimpan ke `laporan_warkop_walikota.txt` dengan mode tambah (`a`). Saat **Tutup Kasir**, program menjumlahkan transaksi yang tanggalnya sama persis dengan tanggal yang diinput di awal.

Stok tidak disimpan ke file, sehingga kembali ke stok awal setiap kali program dijalankan ulang.
