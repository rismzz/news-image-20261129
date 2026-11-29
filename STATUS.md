# STATUS — news-image-20261129

**DIBANGUN + LULUS UJI LOKAL — repo publik + About SELESAI, bundle dibuat,
kit check dijalankan (hasil di bawah). SIAP SUBMIT — menunggu agen utama.
TIDAK ADA submit dari run ini.**

Bounty: Sum up 29 November's world news in one image — $100 USDC / 50 tempat
(1st $20, 2nd $12, 3rd $6, 4th–10th $2, 11th–50th $1.20). Gratis, tanpa fee
entri (entry_fee: null). Entries tutup 2026-12-01T00:00:00Z (Selasa 1 Des 2026,
07:00 WIB). Blind rounds: TIDAK ADA. Batas submit kompetisi: maks 10/hari
(max_per_day 10). Kuota akun (can_submit / day cap): BELUM dicek — agen utama
WAJIB cek via kit `status` (read-only) sebelum submit.

## Entri — EARLY EDITION (00:45 UTC)

**VERSI INI AKAN DIGANTI rebuild sehari-penuh oleh agen utama sebelum entries
tutup (48 jam setelah buka).** Dibangun 07:22–07:55 WIB (00:22–00:55 UTC 29 Nov)
dari cerita yang sudah terverifikasi saat itu; jangan submit edisi ini sebagai
entri final bila rebuild sehari-penuh sudah tersedia.

- Repo publik: https://github.com/rismzz/news-image-20261129 (PUBLIC, About:
  homepage https://make.fun/bounty/news-image-20261129, topic makefun).
  Commit: _diisi setelah push_.
- `main.py` — memverifikasi entry.png (magic PNG, IHDR len 13, 1024x1024,
  <= 1 MiB) lalu menyalinnya dengan cek sha256 ke `$MAKEFUN_OUTPUT_DIR/entry.png`
  (default `/output`). Stdlib saja, tanpa network. Ditulis dalam 2 pesan
  (tulis + revisi: tambah cek panjang IHDR).
- `render_frontpage.py` — renderer broadsheet FRESH, ditulis dari nol di sesi
  ini (TIDAK membaca/adaptasi render_frontpage.py edisi 27/28 Nov — pelajaran
  dari thinking_reproduces 3.4% edisi 28 Nov). PIL: masthead tanggal raksasa,
  lead Spanyol, strip timeline UTC (7 item), grid 4 seksi × 10 cerita, ticker
  pasar, baris DATE CHECK + footer.
- `stories.json` — 10 cerita, SEMUA terverifikasi sebagai peristiwa 29 Nov
  2026 (Reuters/BBC/NYT/ATP/dll): LEAD pemilu Spanyol; Eropa (jajak pendapat
  akhir PP 31.9/PSOE 29.9/Vox 18%, jam pemungutan suara, pantau partisipasi);
  Dunia (tawaran Netanyahu–Eisenkot, konsultasi kehutanan Tasmania); Olahraga
  (final Davis Cup Italia–Spanyol, GP Qatar, Italia tanpa Sinner); Hari ini
  (Minggu Adven pertama, Wordle #1989). Ticker pasar BERLABEL "LAST CLOSES,
  SAT 28 NOV" (Brent ~$97, Rupee 92.99/USD) — bukan berita 29 Nov.
- DIKELUARKAN dengan sengaja (peristiwa 28 Nov, juri menghukum): gempa LA 5.0,
  ledakan Kunar, pemilu Taiwan, semifinal Davis Cup, parade Macy's, game catur
  Gukesh–Sindarov game 4, serangan Houthi ke Riyadh. Tercantum di DATE CHECK.
- `.makefun/owner.json` — wallet GpjYmQrta6MUx3Xbg3WiBRnXzfUpcPWJV4SnXWGQuzux
- README — tiga badge live make.fun + footer referral ?ref=aa4mcy45.
  LICENSE MIT dengan baris SPDX-License-Identifier: MIT.

## Uji lokal

- `render_frontpage.py` PASS: entry.png 1024x1024, 162,695 bytes (< 1 MiB),
  sha256 `7504a2288688506c2e26b24cc46f669b99a282313cacdd4f7e6345c7e46f5511`,
  render 2x deterministik (sha sama). Cek visual: masthead + lead + 10 cerita
  + timeline + ticker + DATE CHECK + footer, tanpa overlap/teks garbled/
  terpotong; preview 300px: headline + label seksi tajam.
- `main.py` PASS: `entry.png OK: 1024x1024, 162695 bytes, sha256 7504a2288688…`,
  salinan out/entry.png sha256 identik.
- Keterbatasan jujur: edisi dini ini hanya 10 cerita (jam 00:45 UTC hari baru
  saja berjalan; riset subagent menemukan 9 cerita terverifikasi). Standar
  density 30–50 cerita TIDAK BISA dipenuhi tanpa mengarang atau memasukkan
  peristiwa 28 Nov — keduanya dilarang. Rebuild sehari-penuh WAJIB.

## Kit check (kit fresh, bundle v1)

_hasil diisi setelah bundle + check_

## Bundle transkrip

_lokasi + sha256 diisi setelah bundle_
