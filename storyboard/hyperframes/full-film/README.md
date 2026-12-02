# Project HyperFrames film penuh

Ini satu project HyperFrames editable berformat 9:16 yang menyusun Title Page (Scene 00) dan Scene 1–7 secara berurutan. Setiap scene tetap memiliki komposisi, VO, musik, dan track SFX sendiri dengan caption kata demi kata yang diselaraskan langsung ke audio VO. Durasi timeline 275.276 detik (4.59 menit).

## Buka dan edit

Gunakan Node.js 22 atau lebih baru, ekstrak ZIP, lalu jalankan dari folder `full-film`:

```sh
npx --yes hyperframes@0.9.106 preview
```

Perintah preview membuka HyperFrames Studio di browser dengan timeline lengkap untuk memutar dan mengedit project. Komposisi scene ada di `compositions/scene-XX/`; urutan dan durasi slot ada di `index.html`. Media sumber dikelompokkan di `assets/scene-XX/`.

## Ekspor lokal saat siap

```sh
npx --yes hyperframes@0.9.106 render -o therapy-speak-gone-wrong.mp4
```

Versi MP4 final juga tersedia di `storyboard/exports/therapy-speak-gone-wrong-final.mp4`. `scene-01-trimmed.mp4` adalah footage Scene 1 setelah napas/jeda jelas dipotong dengan panduan waveform; file fixed asli juga disertakan di `assets/scene-01/video/`.
