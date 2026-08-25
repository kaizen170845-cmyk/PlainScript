# Contributing to PlainScript

PlainScript menerima kontribusi kode, grammar, dokumentasi, contoh, benchmark, dan pengujian. Perubahan besar pada syntax atau runtime sebaiknya dimulai dari issue atau design note agar komunitas dapat menilai dampaknya sebelum implementasi.

## Alur kerja

Fork repositori, buat branch yang fokus pada satu perubahan, tambahkan atau perbarui test, lalu jalankan `python3 run_tests.py`. Pull request harus menjelaskan masalah, keputusan desain, kompatibilitas terhadap syntax yang ada, serta contoh PlainScript yang dapat dibaca pemula.

Jaga perubahan tetap kecil. Hindari menambahkan dependensi hanya untuk kenyamanan lokal. Parser, evaluator, dan diagnostic code harus memiliki jalur error yang diuji. Perubahan grammar harus memperbarui README atau dokumen spesifikasi terkait.

## Standar pull request

| Area | Harapan |
|---|---|
| Kebenaran | Test baru menangkap perilaku yang diubah |
| Keterbacaan | Kode dan contoh mudah dibaca |
| Kompatibilitas | Breaking change diberi alasan dan catatan migrasi |
| Keamanan | Tidak ada akses jaringan atau eksekusi tersembunyi |
| Dokumentasi | Fitur publik memiliki contoh |

Dengan mengirim kontribusi, Anda menyatakan bahwa Anda memiliki hak untuk mengirimkannya dan setuju kontribusi didistribusikan di bawah lisensi proyek.
