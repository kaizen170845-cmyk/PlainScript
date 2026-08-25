# PlainScript

> **Write software that reads like English. Build systems that scale beyond a toy.**

PlainScript adalah proyek bahasa pemrograman open source yang berangkat dari satu gagasan sederhana: pemula seharusnya dapat membaca kode tanpa terlebih dahulu mempelajari hutan simbol, sementara pengembang berpengalaman tetap membutuhkan jalur menuju aplikasi nyata.

Visinya luas: satu bahasa dengan sintaks English-like untuk skrip otomasi, aplikasi command-line, layanan cloud, API, aplikasi web, desktop, mobile, game, perangkat lunak AI, alat sistem operasi, dan aplikasi berbasis database. Visi ini adalah arah produk, bukan klaim bahwa seluruh kemampuan tersebut sudah tersedia hari ini.

## Status proyek

| Komponen | Status saat ini | Arah berikutnya |
|---|---|---|
| Interpreter baris per baris | Tersedia sebagai prototipe Python | Lexer dan parser AST formal |
| Variabel, teks, angka, boolean | Tersedia | Sistem tipe eksplisit integer, float, text, list, dictionary, object |
| Kondisi dan loop | Tersedia | AST control-flow dan diagnostik lebih kaya |
| Fungsi, parameter, return | Tersedia | Optional, named, anonymous function, closure, recursion |
| List dan komentar | Tersedia | Collections standar yang lebih lengkap |
| CLI | `run` melalui Python tersedia | `PlainScript run`, `build`, `test`, `format`, `check`, `publish` |
| Bytecode dan native compiler | Belum tersedia | VM bytecode lalu backend native lintas platform |
| Standard library | Belum tersedia | File, HTTP, JSON, database, concurrency, logging, testing |
| Package manager | Belum tersedia | Registry resmi, lockfile, verifikasi paket |

**Rilis saat ini adalah proof of concept.** Jangan gunakan untuk produksi; gunakan untuk bereksperimen, menguji sintaks, dan ikut membentuk desain bahasa.

## Contoh PlainScript

```text
Create variable username with value John.

If username is equal to John,
Show Welcome administrator.
Otherwise,
Show Access denied.
End condition.

Define function greet using person.
Show Hello.
Show person.
End function.

Call greet using John.

Repeat 5 times,
Show Running.
End repeat.
```

Sumber dirancang untuk menghindari tanda baca tradisional. Dalam prototipe ini, koma menandai pembuka blok dan titik menandai akhir instruksi. Tanda kurung kurawal, titik koma, tanda sama dengan, operator simbolik, dan tanda kutip tidak diperlukan.

## Menjalankan prototipe

```bash
python3 plainscript.py examples/showcase.plain
python3 run_tests.py
```

Antarmuka terminal yang ditargetkan untuk rilis matang:

```text
PlainScript run app.ps
PlainScript build app.ps
PlainScript test app.ps
PlainScript install package web server.
PlainScript format app.ps
PlainScript check app.ps
PlainScript publish package.
```

## Arsitektur target

Compiler dan runtime produksi akan dipisahkan menjadi lapisan yang dapat diuji secara independen.

```text
Source text
    -> Lexer
    -> Parser
    -> Abstract Syntax Tree
    -> Semantic analysis
    -> Type checker
    -> Optimizer
    -> Bytecode or native backend
    -> Runtime and standard library
```

Mode eksekusi akan berkembang bertahap. **Interpreted mode** memprioritaskan iterasi cepat. **Bytecode mode** memakai virtual machine untuk startup dan performa yang lebih baik. **Native compilation mode** menargetkan Windows, Linux, dan macOS pada x86, x64, ARM, dan ARM64 melalui backend yang terisolasi dari front-end bahasa.

Runtime akan dirancang dengan secure defaults, sandboxing, pemeriksaan dependensi, dan package verification. Sasaran performanya adalah lebih cepat dari Python untuk beban umum, kompetitif dengan Go untuk aplikasi layanan, serta memiliki disiplin keamanan memori yang mendekati pendekatan Rust. Sasaran tersebut adalah benchmark yang harus dibuktikan, bukan janji kosong.

## Cakupan ekosistem

Roadmap jangka panjang mencakup standard library untuk string, angka, file, direktori, networking, HTTP, JSON, XML, database, concurrency, waktu, kriptografi, kompresi, logging, dan testing. Lapisan platform kemudian dapat menyediakan SQLite, PostgreSQL, MySQL, dan MariaDB; framework web; target WebAssembly; binding C dan C++; interoperabilitas bertahap dengan Python serta JavaScript; dan tooling untuk VS Code, JetBrains, Neovim, Emacs, serta Visual Studio.

Dukungan aplikasi desktop, mobile, game, AI atau machine learning, dan cloud akan dibangun sebagai paket dan backend resmi setelah fondasi compiler, runtime, keamanan, dan package manager stabil. Urutannya sengaja membosankan. Bahasa yang mencoba membangun semuanya sebelum memiliki parser yang dapat dipercaya hanya menghasilkan poster konferensi.

## Roadmap

**Fase 0 — Prototype.** Menstabilkan interpreter saat ini, memperjelas grammar, menambah diagnostik, dan menjaga test suite tetap hijau.

**Fase 1 — Language core.** Lexer token-based, parser AST, semantic analysis, type checker, formal specification, formatter, linter, dan test runner.

**Fase 2 — Runtime.** Bytecode format, virtual machine, standard library awal, error values, exception recovery, recursion, closures, dan concurrency primitives.

**Fase 3 — Ecosystem.** Package manager, registry, lockfile, dependency scanning, signed package metadata, dokumentasi generator, language server, debugger, dan dukungan IDE.

**Fase 4 — Production platforms.** Backend native lintas platform, WebAssembly, database drivers, web framework, GUI bindings, mobile toolchain, dan integrasi sistem operasi.

**Fase 5 — Scale and adoption.** Benchmark terbuka, compatibility policy, stable language edition, governance komunitas, dokumentasi multibahasa, serta jalur migrasi yang dapat diprediksi.

## Berkontribusi

PlainScript membutuhkan kontribusi pada desain grammar, implementasi parser, runtime, dokumentasi, contoh aplikasi, benchmark, dan pengujian lintas platform. Baca [CONTRIBUTING.md](CONTRIBUTING.md) sebelum membuka pull request. Semua kontribusi tunduk pada [Code of Conduct](CODE_OF_CONDUCT.md).

## Lisensi

Kode sumber dilisensikan di bawah [MIT License](LICENSE). Dokumen desain dan dokumentasi proyek juga dapat digunakan, dimodifikasi, dan didistribusikan sesuai lisensi yang sama.

## Struktur proyek

```text
plainscript.py              interpreter dan CLI prototipe
examples/showcase.plain    demonstrasi fitur
 tests/test_plainscript.py  pengujian regresi
run_tests.py                harness pengujian tanpa dependensi eksternal
ARCHITECTURE.md             desain compiler dan runtime target
ROADMAP.md                  milestone publik
```
