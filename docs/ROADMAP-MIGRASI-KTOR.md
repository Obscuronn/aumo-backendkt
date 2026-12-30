# Roadmap Migrasi Backend Aumo ke Kotlin/Ktor

Ruang lingkup: ASP.NET Core dan `archiver-service` (C++) digabung menjadi satu aplikasi Ktor.

## Neraca Awal (29 Desember 2026)

| Pos | Saldo |
|---|---|
| Kode C# inti (tanpa migrasi dan tes) | ±12.400 baris |
| Migrasi EF (tidak dipindahkan) | ±15.500 baris |
| Tes | 199 kasus, ±3.500 baris |
| Controller / endpoint | 15 / ±51 |
| Tabel (DbSet) eksplisit, di luar Identity | 18 |
| Arsip C++ | ±640 baris |
| Kerangka Kotlin yang sudah ada | ±120 baris |

## Prinsip

- Skema database dipertahankan apa adanya.
- Pemindahan dilakukan per modul.
- Kontrak API tidak berubah.

## Posisi Akhir

| Pos | Sebelum | Sesudah |
|---|---|---|
| Bahasa backend | C# dan C++ | Kotlin |
| Proses dalam kontainer | 3 | 1 |

## A. Fondasi

- [x] 1. Bekukan fitur .NET.
- [x] 2. Catat kontrak seluruh endpoint.
- [x] 3. Simpan contoh respons sebagai acuan.
- [x] 4. Rapikan modul Gradle.
- [ ] 5. Atur CI.
- [ ] 6. Atur konfigurasi environment.
- [ ] 7. Siapkan logging.
- [ ] 8. Seragamkan format error.
- [ ] 9. Siapkan Docker untuk pengembangan.

## B. Data

- [ ] 10. Pilih pustaka data (usulan: Exposed).
- [ ] 11. Atur koneksi PostgreSQL.
- [ ] 12. Petakan tabel Identity.
- [ ] 13. Petakan akun dan periode.
- [ ] 14. Petakan jurnal dan buku besar.
- [ ] 15. Petakan tabel lainnya.
- [ ] 16. Atur transaksi database.
- [ ] 17. Ganti kunci periode per pengguna.

## C. Autentikasi

- [ ] 18. Verifikasi hash password lama.
- [ ] 19. Register dan login.
- [ ] 20. Sesi cookie.
- [ ] 21. Login Google.
- [ ] 22. JWT untuk klien yang memakainya.
- [ ] 23. CORS dan proteksi percobaan login.

## D. Domain akuntansi

- [ ] 24. Model domain.
- [ ] 25. Validasi input.
- [ ] 26. Pintu posting jurnal.
- [ ] 27. Saldo debit-kredit dan penomoran.
- [ ] 28. Buka dan tutup periode.

## E. Endpoint

- [ ] 29. Health dan Home.
- [ ] 30. Bagan akun.
- [ ] 31. Periode.
- [ ] 32. Jurnal umum.
- [ ] 33. Jurnal penyesuaian.
- [ ] 34. Jurnal penutup.
- [ ] 35. Buku besar.
- [ ] 36. Neraca saldo.
- [ ] 37. Kertas kerja.
- [ ] 38. Laba rugi.
- [ ] 39. Posisi keuangan.
- [ ] 40. Perubahan modal dan arus kas.
- [ ] 41. Dashboard.
- [ ] 42. Notifikasi.
- [ ] 43. Settings.

## F. Integrasi

- [ ] 44. Penyimpanan berkas (S3/Cloudinary).
- [ ] 45. Impor dan ekspor Excel.
- [ ] 46. Cache Redis.

## G. Pengujian

- [ ] 47. Porting tes.
- [ ] 48. Rekonsiliasi angka .NET terhadap Ktor.
- [ ] 49. Uji frontend.

## H. Arsip (C++ ke Kotlin)

- [ ] 50. Buat paket `archiver` di `au-infrastructure`.
- [ ] 51. Pindahkan konfigurasi: koneksi database, `ARCHIVE_INTERVAL_MINUTES`, `ARCHIVE_PURGE_ENABLED`.
- [ ] 52. Tunggu tabel `GeneralJournal` tersedia.
- [ ] 53. Buat schema dan tabel `archive`, lalu sinkronkan kolom baru.
- [ ] 54. Porting proses salin untuk periode tertutup.
- [ ] 55. Porting proses purge beserta syarat periodenya.
- [ ] 56. Pertahankan kunci `aumo_generaljournal_sync`, bersama fitur pemulihan periode.
- [ ] 57. Jalankan saat start dan berkala; hentikan dengan aman saat aplikasi mati.
- [ ] 58. Uji idempotensi: dijalankan dua kali, hasilnya tetap sama.
- [ ] 59. Rekonsiliasi jumlah baris, debit, dan kredit sebelum serta sesudah purge.

## I. Deploy

- [ ] 60. Ganti Dockerfile menjadi dua tahap: build Gradle, lalu runtime JRE.
- [ ] 61. Hapus tahap build C++ dan .NET.
- [ ] 62. Hapus Supervisor karena prosesnya tinggal satu.
- [ ] 63. Hapus Nginx; Ktor langsung melayani port 10000, termasuk `/health`, `/api`, dan respons root.
- [ ] 64. Batasi memori JVM, lalu uji di Render.

## J. Peralihan

- [ ] 65. Deploy paralel dengan `ARCHIVE_PURGE_ENABLED=false` pada layanan baru.
- [ ] 66. Alihkan trafik, lalu aktifkan purge pada layanan baru setelah layanan lama berhenti.
- [ ] 67. Arsipkan .NET dan C++.

## Catatan Audit

- Risiko tertinggi: butir 18, 26–28, 48, 55, dan 59.
- README `archiver-service` menyatakan data sumber tidak dihapus, padahal kodenya menjalankan purge secara bawaan. Kode dijadikan acuan.
- Bila Nginx dipertahankan, lewati butir 63 dan arahkan upstream ke Ktor.
- Migrasi EF gagal pada database kosong (`InitialCreate` membuat ulang tabel yang sudah ada). Rekaman memakai skema dari model. Contoh respons ada di `docs/contoh-respons/`.
- Belum direkam: login Google, kurs, indikator pasar, pengaturan akun, dan jurnal pembalik yang berhasil.
