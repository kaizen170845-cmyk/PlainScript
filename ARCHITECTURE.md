# PlainScript Architecture

Dokumen ini memisahkan apa yang sudah berjalan dari arsitektur yang akan dibangun. Prototipe saat ini adalah interpreter line-oriented; target produksi adalah compiler dengan front-end stabil dan beberapa backend eksekusi.

## Front-end compiler

Lexer mengubah sumber menjadi token kata kunci, identifier, literal, operator English, koma, titik, dan newline. Lexer menolak tanda baca di luar koma dan titik dengan diagnostik yang menunjuk baris serta kolom.

Parser mengubah token menjadi AST. Node awal yang diperlukan adalah `CreateVariable`, `ChangeVariable`, `Show`, `Ask`, `StoreAnswer`, `If`, `RepeatTimes`, `RepeatWhile`, `FunctionDefinition`, `Call`, `Return`, `CreateList`, dan `AddToList`. Parser menggunakan grammar blok eksplisit sehingga akhir blok dapat dipastikan tanpa braces.

Semantic analysis membangun symbol table, memeriksa deklarasi ganda, unresolved names, jumlah parameter, dan konteks `Return`. Type checker memvalidasi operasi angka, perbandingan, list, dictionary, object, dan custom type. Optimizer dapat melakukan constant folding, dead branch elimination, dan pengurangan alokasi string setelah AST terbukti benar.

## Type system

PlainScript akan memiliki tipe `Integer`, `Float`, `Boolean`, `Text`, `List`, `Dictionary`, `Object`, `Function`, dan `Task`. Tipe custom dibuat melalui `Define type` dan class melalui `Define class`. Inferensi lokal dapat memudahkan pemula, sedangkan anotasi opsional memberi kontrol kepada profesional. Nilai nullable dan error harus eksplisit pada boundary library.

Memory safety adalah tanggung jawab runtime dan backend. Implementasi produksi sebaiknya memilih ownership atau garbage collection yang terukur, lalu mempublikasikan trade-off melalui benchmark; prototipe Python tidak menyelesaikan persoalan ini.

## Execution model

Interpreter langsung mengevaluasi AST untuk feedback cepat. Bytecode compiler menurunkan AST ke instruksi stack-based atau register-based untuk VM portabel. Native backend menurunkan IR typed ke target Windows, Linux, dan macOS pada x86, x64, ARM, dan ARM64. Front-end tidak boleh mengetahui detail platform.

Setiap program berjalan dalam process context, memiliki exit status, stdout, stderr, environment terkontrol, dan cancellation boundary. Task concurrency menggunakan structured concurrency agar task tidak bocor ketika parent selesai.

## Standard library

Standard library dibagi menjadi modul kecil: `text`, `number`, `file`, `directory`, `network`, `http`, `json`, `xml`, `database`, `time`, `crypto`, `compression`, `logging`, `testing`, dan `concurrency`. Driver database dimulai dari SQLite, kemudian PostgreSQL, MySQL, dan MariaDB. API harus stabil per language edition dan memiliki implementasi fallback yang jelas.

## Package manager

Package manager akan memakai manifest, semantic version constraint, lockfile reproducible, cache lokal, registry, checksum, signature metadata, dan audit dependency. Perintah targetnya adalah `install`, `update`, `remove`, dan `publish`. Package tidak boleh memperoleh akses sistem secara diam-diam; capability dan sandbox policy harus terlihat di manifest.

## Tooling dan interoperability

Formatter, linter, language server, debugger, documentation generator, dan test runner dibangun di atas AST serta source map yang sama. C ABI menjadi boundary interoperabilitas pertama. Binding C++, Rust, Python, dan JavaScript mengikuti setelah ABI, packaging, dan error model stabil. Integrasi browser memakai WebAssembly, sedangkan aplikasi mobile dan desktop memakai native host bindings.

## Error model

Semua error compiler memuat lokasi, kategori, penyebab, dan saran perbaikan dalam plain English. Runtime membedakan programmer error, input error, IO error, dan cancellation. Bahasa mendukung error values serta exception recovery, tetapi library wajib mendokumentasikan mana yang dipakai agar kegagalan tidak berubah menjadi kabut.
