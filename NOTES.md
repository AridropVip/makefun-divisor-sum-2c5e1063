# NOTES — u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063

- Bounty: 128 Big Numbers Divisor Sum: Fastest Python (best test score; tie = repo terkompresi terkecil, lalu entry lebih awal)
- Deadline: 2026-12-20 12:00 WIB
- Judul usulan: Divisor sums for 128 big numbers: deterministic Miller-Rabin + Pollard-Brent
- Repo usulan: AridropVip/makefun-divisor-sum-2c5e1063
- Catatan: readme_template brief ini kosong ("None"); README dibuat mengikuti bentuk template brief lain (badge slug, owner AridropVip, referral bkjzhyad). Karena tie-break ukuran repo, pertimbangkan tidak menyertakan NOTES.md/output lokal ke repo entry.

## Desain
- Baca /input/<id>.in, tulis /output/<id>.out (fallback lokal ./input -> ./output).
- Trial division prima kecil <=37, Miller-Rabin deterministik 7 basis untuk n<2^64 (termasuk guard basis % n == 0), Pollard-Brent deterministik (c=1,2,...; batch gcd 128) untuk komposit; sigma dari eksponen faktorisasi; cache X duplikat.
- Deterministik, stdlib saja (os, math.gcd), tanpa jaringan/secret.

## Validasi lokal (Python 3.12.3 lokal; grader 3.13)
- Brute-force sigma untuk semua X=2..499 (chunk <=128): cocok semua.
- Contoh: 12->28; 999999937->999999938; 1000000016000000063->1000000018000000080 (nilai terkoreksi di RULES).
- Kasus khusus cocok: 2->3, 4->7, 2^62-1=4611686018427387903->6148914702689763328 (dicek independen via faktor 3 x 2147483647 x 715827883), pseudoprima kuat 3215031751 dan 3825123056546413051, kuadrat prima 2147483647^2, prima Mersenne 2^61-1, 10^18; cross-check trial-division untuk semua kasus <10^12.
- Performa: 128 angka berisi 11 semiprima keras faktor ~2^31 (produk ~2^62) + campuran prima/pangkat: 0,295 dtk termasuk start Python (batas 0,75 dtk).
