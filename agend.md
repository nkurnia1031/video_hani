# Agenda request

## Uji prototipe AniCraft untuk gestur karakter 06B

- **Request:** Bangun CLI AniCraft lokal dan coba satu gestur penjelasan yang halus pada karakter pembicara kiri dari SVG Storyset. Ekspor Lottie ke preview HyperFrames terpisah; jangan mengganti produksi 06B.
- **Rangkaian skill:** Ask Matt → grill-with-docs (grilling + domain-modeling) → prototype → storyboard-motion-camera → hyperframes → hyperframes-cli.
- **Keputusan grill:** Gunakan armature bentuk yang didukung AniCraft walau belum setara mesh Asset Warp; pertahankan kaki menapak; evaluasi lewat preview Lottie terpisah.
- **Hasil:** CLI AniCraft 0.3.0 dibangun dan dijalankan lokal. Rig dua tulang menghasilkan gestur lengan kontinu pada 30 fps; posisi kaki tetap. Ekspor Lottie membakukan easing sebagai sampel per frame.
- **Validasi:** HyperFrames 0.10.1 Chromium check dan snapshot pada 0.0–2.2 dtk lulus tanpa error/peringatan. Preview terpisah aktif di http://localhost:3002/#project/preview.
- **Batas cakupan:** Hanya karakter pembicara kiri dan satu gestur; komposisi produksi 06B tidak disentuh.
- **Status:** Selesai sebagai prototipe lokal pada branch `prototype/anicraft-character-rig`; menunggu tinjauan pengguna.

## Gabungkan AniCraft ke main dan terbitkan demo live

- **Request:** Gabungkan branch `prototype/anicraft-character-rig` ke `main` dan terbitkan hasilnya ke GitHub Pages.
- **Rangkaian skill:** Ask Matt → grill-with-docs (grilling + domain-modeling) → verifikasi HyperFrames/GitHub Pages.
- **Keputusan grill:** Pertahankan prototipe sebagai demo terpisah sesuai persetujuan sebelumnya; jangan ganti scene 06B produksi.
- **Hasil verifikasi:** GitHub Pages mengambil branch `main` dari root; path preview dapat diterbitkan langsung.
- **Hasil:** Prototipe di-fast-forward ke `main` (`def5df7`); player publik responsif ditambahkan dan di-push (`3f1dde3`). Scene 06B produksi tetap.
- **Demo:** https://nkurnia1031.github.io/video_hani/storyboard/hyperframes/scene-06/anicraft-prototype/demo.html
- **Validasi:** GitHub Pages build/deploy sukses; halaman player dan aset mengembalikan HTTP 200; halaman diperiksa di Chromium desktop dan mobile. HyperFrames CI untuk tujuh scene sukses.
- **Status:** Selesai.

## Riset opsi warp 2D berbasis CLI/AI dan overlap karakter AniCraft

- **Request:** Hasil AniCraft cukup baik, tetapi urutan sambungan/layer tangan terlihat terbalik; tanyakan alternatif warp selain Adobe Animate yang bisa dikendalikan lewat CLI atau AI.
- **Rangkaian skill:** Ask Matt → research (dokumentasi resmi); grill-with-docs sebelum revisi storyboard/rig.
- **Temuan:** Gejala tangan yang tertutup/menimpa anggota tubuh kemungkinan masalah urutan gambar (draw order), bukan kebutuhan warp baru. Rive adalah kandidat utama untuk percobaan CLI + coding agent; OpenToonz Plastic punya kontrol eksplisit mesh/skeleton/stacking order tetapi berorientasi editor; Blender bisa diotomasi dengan Python/CLI namun perlu setup rig lebih banyak.
- **Keputusan grill:** Belum ada perubahan yang diminta. Sebelum mengubah rig AniCraft atau mencoba tool baru, lakukan grill-with-docs dan pertahankan animasi produksi sampai disepakati.
- **Hasil:** Riset sumber primer ditulis di `docs/research/warp-tools-cli-ai.md`. Demo AniCraft saat ini tetap tersedia.
- **Status:** Riset selesai; belum ada revisi animasi.

## Perbaiki overlap AniCraft dan buat pembanding Rive

- **Request:** Koreksi posisi sambungan/layer tangan pada demo AniCraft dan buat perbandingan Rive.
- **Rangkaian skill:** Ask Matt → grill-with-docs (grilling + domain-modeling) → prototype → storyboard-motion-camera → design-taste-frontend → HyperFrames/HyperFrames CLI.
- **Keputusan grill:** Pakai karakter dan gestur yang sama di kedua versi; bandingkan overlap tangan, keluwesan gerak, dan alur CLI/AI. Demo Rive berdampingan dan terpisah dari produksi 06B.
- **Temuan awal:** AniCraft memegang lengan sebagai satu layer di depan atau belakang seluruh ilustrasi. Solusi uji membagi gambar statis pada sendi kedalaman: torso foreground, lengan bergerak, kaki/background.
- **Batas:** Pertahankan sumber Storyset; jangan mengganti animasi 06B produksi.
- **Perbaikan:** Layer AniCraft kini torso foreground → armature → kaki/background. Pembanding Rive memakai dua tulang, bobot vertex di lengan atas, dan timing pose yang mengikuti AniCraft.
- **Hasil CLI/AI:** AniCraft menyediakan operasi headless, skrip perintah, dan MCP. Rive menyediakan RML teks yang dapat diedit agen dan CLI untuk verify, inspect, serta capture.
- **Validasi:** Rive `--verify` 0 error/0 warning; HyperFrames Chromium check bersih pada lint/runtime/layout; delapan snapshot membandingkan pose awal, gerak, puncak, kembali, dan hold. Rive MP4 90 frame/30 fps/3 detik.
- **Demo:** https://nkurnia1031.github.io/video_hani/storyboard/hyperframes/scene-06/anicraft-prototype/comparison.html
- **Validasi akhir halaman:** copy-lint 0 FAIL/0 WARN; layout check 1440, 390, dan 320 px tidak menemukan overflow atau tab-wrap; fokus tautan skip terlihat. Snapshot visual menunjukkan dua karakter dan layer diagram, meski no-visual check templat tidak menghitung visual animasi tersebut.
- **Gate desain:** `GATE: DONE ("langsung gabung saja ke branch utama dan live demo hasil akhirnya")`. Quick consistency terakhir mencatat 29 FAIL/10 WARN; tiga `no-visual` merupakan false positive pada dua preview bergerak dan diagram, sedangkan sisanya menerapkan pola situs promosi layar penuh (tinggi section 100vh, grid 12 kolom, satu adegan) yang tidak cocok dengan alat pembanding responsif ini. Pemeriksaan HyperFrames/Rive tetap lulus.
- **Status:** Selesai; perubahan di-push ke `main` dan demo live diperiksa setelah deploy.
