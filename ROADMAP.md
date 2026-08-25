# PlainScript Roadmap

Roadmap ini menjaga visi tetap besar tanpa berpura-pura bahwa desktop, web, mobile, database, game, AI, dan cloud dapat muncul dalam satu rilis. Setiap fase memiliki prasyarat teknis.

| Fase | Fokus | Kriteria selesai |
|---|---|---|
| 0 | Prototype | Interpreter stabil, contoh berjalan, regresi teruji |
| 1 | Core language | Lexer, parser AST, grammar formal, type checker, formatter, linter |
| 2 | Runtime | Bytecode VM, standard library inti, errors, tasks, profiling |
| 3 | Ecosystem | Package manager, registry, lockfile, signatures, LSP, debugger |
| 4 | Platforms | Native targets, WebAssembly, database, HTTP, GUI dan mobile bindings |
| 5 | Adoption | Stable edition, benchmark terbuka, IDE support, governance dan dokumentasi |

## Prioritas 90 hari

Pertama, stabilkan grammar dan ubah parser line-oriented menjadi lexer token-based tanpa merusak gaya English-like. Kedua, tambahkan AST dan diagnostik yang menyebut lokasi kesalahan. Ketiga, tetapkan type system minimum untuk integer, float, boolean, text, list, dan function. Keempat, buat command runner dengan subcommand `run`, `test`, `check`, dan `format`.

## Definisi production-ready

PlainScript baru disebut production-ready apabila program dapat dibangun ulang secara deterministik, dependency dapat dikunci dan diverifikasi, error memiliki source location, runtime memiliki benchmark lintas platform, dan perubahan bahasa mengikuti compatibility policy. Jumlah fitur bukan ukuran kesiapan; program yang dapat gagal dengan jelas lebih berharga daripada demo yang tampak megah.
