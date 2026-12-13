# reward-reality-check

Pemeriksa kewajaran reward berbasis **GenLayer**: sebuah Intelligent Contract yang memverifikasi apakah janji reward sebuah program benar-benar nyata dan wajar, dengan membandingkannya terhadap data web memakai validator AI.

## Masalah

Banyak program reward, airdrop, dan kampanye quest menjanjikan imbalan besar tanpa bukti bahwa dana atau distribusinya benar-benar ada. Peserta sulit membedakan program yang sah dari yang menyesatkan, karena klaimnya tersebar di halaman web, pengumuman, dan syarat ketentuan yang tidak terstruktur — sesuatu yang tidak bisa dinilai kontrak pintar biasa.

## Cara kerja di GenLayer

1. Pengguna mengirim tautan program reward beserta klaimnya (jumlah reward, syarat, dan jadwal distribusi) ke Intelligent Contract.
2. Kontrak mengambil data dari web — kemampuan native GenLayer untuk mengakses internet — lalu meminta validator AI menilai konsistensi klaim: apakah syaratnya masuk akal, apakah ada bukti dana/distribusi, dan apakah ada tanda-tanda penipuan.
3. Para validator mencapai konsensus melalui Optimistic Democracy GenLayer, sehingga penilaian tidak bergantung pada satu model atau satu pihak.
4. Kontrak mencatat hasil sebagai status `REALISTIC` (wajar), `SUSPICIOUS` (mencurigakan), atau `UNVERIFIABLE` (tidak dapat diverifikasi), lengkap dengan skor kepercayaan dan alasan singkat.

## Fitur utama

- Verifikasi klaim reward terhadap sumber web langsung dari dalam kontrak.
- Skor kepercayaan dan alasan penilaian yang transparan dan dapat diaudit on-chain.
- Pemeriksaan ulang berkala untuk mendeteksi perubahan syarat atau jadwal distribusi.
- Riwayat penilaian per program agar komunitas bisa melihat rekam jejaknya.

## Status

Proyek ini adalah rancangan Intelligent Contract GenLayer. Implementasi kontrak dan antarmuka pengguna akan ditambahkan pada tahap berikutnya.
