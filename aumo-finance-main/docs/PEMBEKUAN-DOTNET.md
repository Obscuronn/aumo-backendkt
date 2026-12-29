# Pembekuan Fitur .NET

Berlaku mulai 29 Desember 2026. Acuan: commit `17f897d`.

Cakupan: `backend/` dan `archiver-service/`.

| Perubahan | Status |
|---|---|
| Fitur, endpoint, atau kolom baru | Ditolak |
| Perbaikan bug kritis, keamanan, atau angka laporan | Diizinkan |
| Dokumentasi dan tes | Diizinkan |

Setiap perbaikan yang diizinkan wajib dicatat di bawah dan diterapkan juga pada versi Kotlin. Bila mengubah kontrak, perbarui `KONTRAK-API.md`.

Pembekuan berakhir saat trafik sudah dialihkan ke Ktor.

## Catatan Perbaikan Selama Pembekuan

| Tanggal | Commit | Perubahan | Sudah di Kotlin |
|---|---|---|---|
