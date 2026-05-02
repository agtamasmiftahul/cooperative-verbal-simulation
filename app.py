import streamlit as st

# Konfigurasi Halaman
st.set_page_config(page_title="Tes Verbal Koperasi (Lanjutan)", page_icon="📈", layout="centered")

st.title("📈 Simulasi Tes Verbal Tingkat Lanjut: Manajerial & Koperasi")
st.write("Uji perbendaharaan kata, analogi manajerial, dan nalar analitis literatur ekonomi/koperasi. Soal dirancang dengan tingkat kesulitan tinggi (HOTS).")

# Data 100 Soal Verbal (Format: Pertanyaan|OpsiA|OpsiB|OpsiC|OpsiD|OpsiE|IndexJawabanBenar)
raw_data = """1. Koperasi : Anggota = Perseroan Terbatas : ...|Direktur|Komisaris|Manajer|Pemegang Saham|Pemerintah|3
2. Simpanan Wajib : Mengikat = Simpanan Sukarela : ...|Tetap|Fleksibel|Memaksa|Hilang|Terbatas|1
3. Manajer : Operasional = Pengawas : ...|Pendanaan|Investasi|Audit|Produksi|Pemasaran|2
4. Inflasi : Harga Naik = Deflasi : ...|Harga Stabil|Uang Beredar Banyak|Suku Bunga Naik|Harga Turun|Pajak Turun|3
5. Laba Ditahan : PT = Dana Cadangan : ...|Firma|CV|Koperasi|BUMN|Yayasan|2
6. BUMDes : Kepala Desa = Koperasi Desa : ...|Bupati|Camat|Manajer|Rapat Anggota|Dinas Koperasi|3
7. Kuorum : Sah = Defisit : ...|Untung|Laba|Rugi|Seimbang|Pailit|2
8. Dividen : Saham = SHU : ...|Bunga|Partisipasi|Obligasi|Pajak|Gaji|1
9. Sentralisasi : Pusat = Desentralisasi : ...|Nasional|Global|Otonomi|Monopoli|Oligopoli|2
10. AD/ART : Konstitusi = Rencana Kerja : ...|Undang-Undang|Evaluasi|Strategi|Visi|Sejarah|2
11. Kreditur : Pinjaman = Investor : ...|Saham|Modal|Gaji|Laba|Hutang|1
12. Aset : Kewajiban + Ekuitas = Pendapatan : ...|Beban + Laba|Beban - Laba|Pajak + Beban|Modal - Hutang|Investasi|0
13. Ritel Modern : Konglomerasi = Toko Koperasi : ...|Monopoli|Kapitalisme|Ekonomi Kerakyatan|Sosialisme|Liberalisme|2
14. Rekrutmen : Pegawai = RAT : ...|Pajak|Pengurus Baru|Keputusan Anggota|Laporan Keuangan|Konsumen|2
15. Tengkulak : Manipulasi = Koperasi : ...|Eksploitasi|Keadilan|Spekulasi|Monopoli|Kartel|1
16. Likuiditas : Jangka Pendek = Solvabilitas : ...|Jangka Menengah|Jangka Panjang|Harian|Tahunan|Seketika|1
17. Aktiva Tetap : Gedung = Aktiva Lancar : ...|Mesin|Kendaraan|Kas|Tanah|Hak Paten|2
18. Grosir : Pemasok = Anggota Koperasi : ...|Pesaing|Pemilik dan Pelanggan|Pegawai|Pengawas|Auditor|1
19. NPL (Kredit Macet) : Risiko = SHU Tinggi : ...|Ancaman|Prestasi|Kegagalan|Kecurangan|Hukuman|1
20. Transparansi : Laporan = Akuntabilitas : ...|Rahasia|Kepercayaan|Tanggung Jawab|Manipulasi|Kebohongan|2
21. Surplus : Sisa = Kelangkaan : ...|Banyak|Defisit|Limpahan|Berlebih|Murah|1
22. Elastis : Permintaan = Fluktuatif : ...|Harga|Tetap|Stabil|Pajak|Hukum|0
23. Ekspor : Devisa = Simpanan Anggota : ...|Hutang|Pajak|Modal Koperasi|Inflasi|Biaya|2
24. Monopoli : Satu Penjual = Oligopoli : ...|Banyak Pembeli|Beberapa Penjual|Tidak Ada Penjual|Penjual Tunggal|Pasar Bebas|1
25. Agio : Premi = Disagio : ...|Diskon/Potongan|Pajak|Bunga|Denda|Laba|0
26. Edukasi : Literasi = Restrukturisasi : ...|Penghancuran|Penyesuaian/Penataan|Kebingungan|Kekacauan|Penyitaan|1
27. Dividen : Laba = Insentif : ...|Kinerja|Gaji|Potongan|Pajak|Denda|0
28. Amortisasi : Aset Tak Berwujud = Depresiasi : ...|Kas|Hutang|Aset Tetap Berwujud|Modal|Piutang|2
29. Ekspansi : Pembesaran = Likuidasi : ...|Pengembangan|Pembubaran/Pencairan|Pembangunan|Pembelian|Investasi|1
30. Visi : Masa Depan = Misi : ...|Langkah Saat Ini|Sejarah Masa Lalu|Anggaran|Evaluasi|Kenangan|0
31. Sinonim dari kata **Ekuitas** adalah...|Hutang|Kekayaan Bersih/Modal|Pajak|Beban|Laba|1
32. Sinonim dari kata **Fiskal** adalah...|Perbankan|Moneter|Keuangan Negara/Pajak|Kreditur|Investasi|2
33. Sinonim dari kata **Afiliasi** adalah...|Pemisahan|Pertentangan|Kemitraan/Hubungan|Ancaman|Pesaing|2
34. Sinonim dari kata **Inklusif** adalah...|Eksklusif|Terbatas|Menyeluruh/Terbuka|Kecil|Tertutup|2
35. Sinonim dari kata **Agregat** adalah...|Sebagian|Terpisah|Keseluruhan/Total|Terkecil|Pecahan|2
36. Sinonim dari kata **Fluktuasi** adalah...|Stabilitas|Ketidaktetapan/Goncangan|Kecepatan|Ketepatan|Kemunduran|1
37. Sinonim dari kata **Intervensi** adalah...|Pembiaran|Campur Tangan|Dukungan|Penolakan|Kemerdekaan|1
38. Sinonim dari kata **Komprehensif** adalah...|Sempit|Terbatas|Menyeluruh/Luas|Sebagian|Singkat|2
39. Sinonim dari kata **Rentabilitas** adalah...|Kapasitas Utang|Kapasitas Produksi|Kemampuan Menghasilkan Laba|Kemampuan Membayar Hutang|Kecepatan Distribusi|2
40. Sinonim dari kata **Sinergi** adalah...|Gesekan|Kompetisi|Kerja Sama/Kolaborasi|Permusuhan|Isolasi|2
41. Sinonim dari kata **Signifikan** adalah...|Biasa saja|Tidak Berarti|Penting/Berarti|Kecil|Samar|2
42. Sinonim dari kata **Prudensial** adalah...|Ceroboh|Agresif|Berhati-hati/Bijaksana|Cepat|Lambat|2
43. Sinonim dari kata **Delegasi** adalah...|Pemimpin|Penguasa|Perutusan/Penyerahan Wewenang|Penjajah|Pemberontak|2
44. Sinonim dari kata **Justifikasi** adalah...|Tuduhan|Pembenaran/Alasan|Kecurigaan|Penolakan|Pembatalan|1
45. Sinonim dari kata **Akurat** adalah...|Meleset|Perkiraan|Tepat/Saksama|Kasar|Bebas|2
46. Sinonim dari kata **Insentif** adalah...|Hukuman|Pajak|Stimulus/Pendorong|Denda|Tagihan|2
47. Sinonim dari kata **Subsidi** adalah...|Pajak|Denda|Bantuan Keuangan|Hutang|Beban|2
48. Sinonim dari kata **Margin** adalah...|Kerugian|Batas/Selisih|Modal|Pajak|Hutang|1
49. Sinonim dari kata **Validasi** adalah...|Penolakan|Pengujian/Pengesahan|Pemalsuan|Penundaan|Penghapusan|1
50. Sinonim dari kata **Kredibel** adalah...|Bohong|Meragukan|Dapat Dipercaya|Lemah|Buruk|2
51. Antonim dari kata **Defisit** adalah...|Rugi|Hutang|Surplus|Pailit|Krisis|2
52. Antonim dari kata **Otonomi** adalah...|Kebebasan|Kemerdekaan|Ketergantungan/Sentralisasi|Mandiri|Berdaulat|2
53. Antonim dari kata **Eskalasi** adalah...|Peningkatan|Perluasan|Penurunan/Penyusutan|Perkembangan|Pertumbuhan|2
54. Antonim dari kata **Militan** adalah...|Keras|Agresif|Pasif/Damai|Bersemangat|Kuat|2
55. Antonim dari kata **Apatis** adalah...|Cuek|Masa Bodoh|Antusias/Peduli|Dingin|Tertidur|2
56. Antonim dari kata **Stagnan** adalah...|Berhenti|Tetap|Dinamis/Bergerak|Macet|Beku|2
57. Antonim dari kata **Eksplisit** adalah...|Jelas|Nyata|Implisit/Tersirat|Tegas|Terbuka|2
58. Antonim dari kata **Konvergen** adalah...|Memusat|Menyatu|Divergen/Menyebar|Fokus|Tunggal|2
59. Antonim dari kata **Makro** adalah...|Besar|Global|Mikro/Kecil|Luas|Raksasa|2
60. Antonim dari kata **Progresif** adalah...|Maju|Cepat|Regresif/Mundur|Modern|Aktif|2
61. Antonim dari kata **Skeptis** adalah...|Ragu|Curiga|Yakin/Percaya|Pesimis|Takut|2
62. Antonim dari kata **Monopoli** adalah...|Kartel|Oligarki|Persaingan Bebas|Penguasaan|Tunggal|2
63. Antonim dari kata **Sporadis** adalah...|Jarang|Kadang-kadang|Rutin/Teratur|Tersebar|Tidak tentu|2
64. Antonim dari kata **Kolektif** adalah...|Bersama|Kelompok|Individual|Gabungan|Massal|2
65. Antonim dari kata **Nisbi** adalah...|Relatif|Bergantung|Mutlak/Absolut|Berubah|Sementara|2
66. Antonim dari kata **Konvensional** adalah...|Biasa|Umum|Inovatif/Modern|Tradisional|Lama|2
67. Antonim dari kata **Fleksibel** adalah...|Luwes|Mudah|Kaku/Rigid|Lentur|Bebas|2
68. Antonim dari kata **Sentralisasi** adalah...|Pemusatan|Fokus|Desentralisasi|Gabungan|Integrasi|2
69. Antonim dari kata **Pasif** adalah...|Diam|Tenang|Aktif/Agresif|Lambat|Tunduk|2
70. Antonim dari kata **Kredit** adalah...|Hutang|Pinjaman|Debit/Tunai|Cicilan|Tagihan|2
71. (Teks 1) Apa gagasan utama paragraf tersebut?|A. Harga gabah yang selalu turun|B. Transformasi digital rantai pasok Koperasi Desa|C. Monopoli tengkulak di desa|D. Penggunaan aplikasi ERP oleh pemerintah|E. Keluhan petani terhadap koperasi|1
72. (Teks 1) Kata "Bypass" dalam teks bermakna...|A. Memperpanjang jalan|B. Jalan buntu|C. Memotong jalur/mempersingkat|D. Operasi jantung|E. Menambahkan hambatan|2
73. (Teks 1) Berdasarkan teks, apa manfaat utama aplikasi ERP bagi koperasi?|A. Menyulitkan petani|B. Menghapus peran manajer|C. Memantau stok gabah secara real-time dan transparan|D. Mengurangi keuntungan koperasi|E. Menjual data petani ke pihak ketiga|2
74. (Teks 1) Kesimpulan dari teks tersebut adalah...|A. Digitalisasi dapat memutus rantai tengkulak dan menyejahterakan petani|B. Tengkulak adalah mitra terbaik petani|C. Koperasi tidak butuh teknologi|D. Aplikasi ERP hanya membuang anggaran|E. Petani menolak integrasi data|0
75. (Teks 1) Antonim kata "Terintegrasi" pada teks adalah...|A. Menyatu|B. Terhubung|C. Terpisah/Tercerai-berai|D. Berkaitan|E. Kompak|2
76. (Teks 2) Pernyataan yang benar mengenai Koperasi dan BUMDes menurut teks adalah...|A. Koperasi adalah bawahan BUMDes|B. BUMDes dimiliki oleh perorangan|C. Koperasi berasaskan keanggotaan, BUMDes berasaskan penyertaan modal desa|D. Keduanya bermusuhan secara hukum|E. Koperasi diatur oleh UU Desa|2
77. (Teks 2) Makna kata "Krusial" dalam konteks bacaan adalah...|A. Sangat genting/Penting|B. Tidak berguna|C. Biasa saja|D. Terlambat|E. Menyulitkan|0
78. (Teks 2) Tujuan dari sinergi antara Koperasi dan BUMDes adalah...|A. Monopoli proyek desa|B. Mencegah tumpang tindih usaha dan memperkuat ekonomi desa|C. Menghancurkan pasar tradisional|D. Mengurangi jumlah penduduk desa|E. Menghindari pajak negara|1
79. (Teks 2) Kata "Sinergi" paling tepat digantikan dengan kata...|A. Kompetisi|B. Friksi|C. Kolaborasi|D. Dominasi|E. Isolasi|2
80. (Teks 2) Menurut teks, BUMDes lebih berfokus pada...|A. Pengumpulan iuran warga|B. Layanan simpan pinjam individu|C. Pengelolaan aset desa dan pelayanan umum|D. Menjual saham di bursa efek|E. Mengatur pemilihan kepala desa|2
81. (Teks 3) Ide pokok teks tersebut membahas tentang...|A. Cara meminjam uang di bank|B. Ancaman NPL dan pentingnya mitigasi risiko likuiditas|C. Keuntungan kredit macet|D. Membubarkan koperasi simpan pinjam|E. Hukum meminjamkan uang|1
82. (Teks 3) Apa dampak langsung dari NPL (Non-Performing Loan) yang tinggi?|A. Koperasi semakin kaya|B. Kepercayaan anggota meningkat|C. Terganggunya likuiditas dan operasional koperasi|D. Bunga pinjaman otomatis turun|E. Pemerintah akan memberi hadiah|2
83. (Teks 3) Kata "Mitigasi" bersinonim dengan...|A. Peningkatan|B. Pembiaran|C. Pengurangan/Pencegahan risiko|D. Pelaporan|E. Hukuman|2
84. (Teks 3) Langkah preventif yang disebutkan untuk mencegah kredit macet adalah...|A. Menyita barang tanpa peringatan|B. Analisis kelayakan kredit yang ketat (Credit Scoring)|C. Memberikan pinjaman kepada siapa saja|D. Menutup layanan pinjaman|E. Meminjam uang ke rentenir|1
85. (Teks 3) Mengapa pencadangan dana (Reserve) penting bagi KSP?|A. Untuk dibagi-bagikan ke pengurus|B. Untuk menghindari pajak|C. Sebagai bantalan (buffer) jika terjadi gagal bayar oleh anggota|D. Untuk membeli mobil dinas|E. Agar terlihat profesional di brosur|2
86. (Teks 4) Fokus pembahasan pada Teks 4 adalah...|A. Cara menghitung modal dasar|B. Peran manajer dalam pemilu|C. Konsep Keadilan Distributif dalam pembagian SHU|D. Memaksa anggota berbelanja|E. Menghapus sistem SHU|2
87. (Teks 4) Dalam koperasi, mengapa anggota yang banyak bertransaksi mendapat SHU lebih besar?|A. Karena dia menyuap pengurus|B. Karena SHU dihitung berdasarkan jasa partisipasi usaha, bukan sekadar besaran modal|C. Karena dia memiliki banyak saham|D. Karena dia adalah keluarga manajer|E. Itu adalah kesalahan sistem|1
88. (Teks 4) Kata "Distributif" bermakna...|A. Pemusatan|B. Pembagian yang adil dan merata|C. Penahanan|D. Penyimpanan|E. Pengumpulan|1
89. (Teks 4) Apa perbedaan utama pembagian laba PT dengan Koperasi menurut teks?|A. PT berdasarkan partisipasi, Koperasi berdasarkan modal|B. PT membagikan rata, Koperasi diundi|C. PT berdasarkan kepemilikan saham/modal, Koperasi berdasarkan persentase jasa usaha anggota|D. Keduanya sama persis|E. PT tidak membagikan laba|2
90. (Teks 4) Nilai dasar apa yang dijunjung tinggi melalui mekanisme pembagian SHU tersebut?|A. Kapitalisme|B. Monopoli|C. Keadilan ekonomi dan gotong royong|D. Oligarki|E. Otoritarianisme|2
91. (Teks 5) Topik utama Teks 5 adalah...|A. Kegagalan KUD di masa lalu|B. Studi kelayakan (Feasibility Study) sebelum ekspansi unit usaha|C. Cara meminjam modal ke bank|D. Menjual aset koperasi|E. Membeli tanah untuk pabrik|1
92. (Teks 5) Apa risiko jika ekspansi dilakukan tanpa *feasibility study*?|A. Koperasi cepat untung|B. Anggota akan senang|C. Potensi *sunk cost* (biaya hangus) dan kerugian finansial|D. Tidak ada risiko sama sekali|E. Pemerintah akan memuji manajer|2
93. (Teks 5) Kata "Penetrasi" dalam frasa "penetrasi pasar" memiliki arti...|A. Menarik diri dari pasar|B. Penerobosan/memasuki pasar baru secara mendalam|C. Menghancurkan pasar pesaing|D. Menutup pasar|E. Membakar pasar|1
94. (Teks 5) Faktor apa saja yang dinilai dalam *Feasibility Study*?|A. Hanya faktor cuaca|B. Warna logo koperasi|C. Aspek pasar, teknis, manajemen, dan finansial|D. Zodiak para pengurus|E. Jumlah pesaing yang bangkrut|2
95. (Teks 5) Kesimpulan paragraf ini mengamanatkan seorang manajer untuk bertindak secara...|A. Impulsif dan terburu-buru|B. Kalkulatif dan rasional|C. Pasif dan diam|D. Agresif tanpa perhitungan|E. Menyerahkan keputusan pada kebetulan|1
96. (Teks 6) Menurut teks, apa peran utama Pengawas dalam resolusi konflik?|A. Menambah masalah|B. Memihak pada Manajer|C. Menjadi mediator independen dan melakukan audit investigasi|D. Melaporkan ke polisi secara sepihak|E. Membubarkan rapat|2
97. (Teks 6) Kata "Fraud" dalam teks perbankan/koperasi berarti...|A. Kesalahan ketik|B. Kerugian alami|C. Kecurangan/Tindak pidana manipulasi keuangan|D. Keterlambatan|E. Keuntungan tiba-tiba|2
98. (Teks 6) Apa yang terjadi jika anggota kehilangan "Trust" (kepercayaan)?|A. Operasional semakin lancar|B. Terjadi *Rush* (penarikan dana massal) yang mengancam likuiditas|C. Anggota semakin banyak menabung|D. SHU akan meningkat|E. Bank akan memberi pinjaman|1
99. (Teks 6) Kata "Resolusi" dalam "Resolusi Konflik" bermakna...|A. Pemecahan/Penyelesaian masalah|B. Penundaan masalah|C. Membesarkan masalah|D. Mengabaikan|E. Menyerah|0
100. (Teks 6) Inti sari dari teks tersebut menekankan pentingnya asas...|A. Kerahasiaan pengurus|B. Keterbukaan (transparansi) dan tata kelola yang baik (Good Corporate Governance)|C. Kekuasaan absolut manajer|D. Penggunaan kekerasan dalam rapat|E. Penutupan akses informasi|1"""

# Teks Bacaan untuk soal Pemahaman Bacaan
teks_bacaan = {
    70: "**Teks 1 (Untuk Soal 71-75)**\n\nKoperasi Desa saat ini dituntut untuk melakukan transformasi digital, khususnya pada rantai pasok (supply chain) komoditas pertanian. Melalui integrasi data menggunakan sistem ERP (Enterprise Resource Planning), Koperasi dapat melakukan *bypass* terhadap jalur distribusi yang panjang. Alih-alih petani harus menjual gabah ke tengkulak yang sering memanipulasi harga pasar, data panen dapat dicatat secara *real-time* di aplikasi koperasi. Dengan demikian, Koperasi dapat langsung menyalurkan hasil tani ke pabrik atau konsumen akhir, menekan biaya logistik, dan memberikan margin keuntungan yang lebih berkeadilan bagi para petani.",
    75: "**Teks 2 (Untuk Soal 76-80)**\n\nSecara yuridis, Koperasi dan Badan Usaha Milik Desa (BUMDes) memiliki landasan hukum yang berbeda. Koperasi tunduk pada UU No. 25 Tahun 1992 yang berbasis keanggotaan sukarela, sementara BUMDes diatur turunan dari UU No. 6 Tahun 2014 tentang Desa yang berbasis penyertaan modal pemerintah desa. Namun, alih-alih saling mematikan, keduanya memiliki peran krusial jika disinergikan. BUMDes dapat berfokus pada pengelolaan aset desa berskala makro (seperti penyediaan air bersih atau infrastruktur pasar), sedangkan Koperasi dapat mengelola ekosistem mikronya dengan menyuplai kebutuhan warung, memberikan modal kerja bagi pedagang, atau mengelola ritel konsumsi.",
    80: "**Teks 3 (Untuk Soal 81-85)**\n\nBagi Koperasi Simpan Pinjam (KSP), likuiditas adalah urat nadi operasional. Salah satu ancaman terbesar yang dapat menyebabkan krisis likuiditas adalah tingginya angka *Non-Performing Loan* (NPL) atau kredit macet. Jika perputaran uang berhenti di tangan peminjam yang gagal bayar, koperasi tidak akan mampu melayani anggota lain yang ingin menarik simpanannya. Oleh karena itu, manajer koperasi wajib melakukan mitigasi risiko melalui analisis *credit scoring* yang rigid sebelum mencairkan dana, serta disiplin dalam menyisihkan sebagian SHU sebagai Dana Cadangan untuk bantalan (*buffer*) risiko kerugian.",
    85: "**Teks 4 (Untuk Soal 86-90)**\n\nPrinsip keadilan distributif sangat kental terasa pada mekanisme pembagian Sisa Hasil Usaha (SHU) dalam Koperasi. Berbeda dengan korporasi berbentuk Perseroan Terbatas (PT) di mana dividen dibagikan murni secara proporsional berdasarkan jumlah saham (modal) yang disetor, koperasi mengadopsi identitas ganda anggotanya: sebagai pemilik sekaligus pengguna jasa. Maka dari itu, undang-undang mengamanatkan agar persentase terbesar pembagian SHU dialokasikan berdasarkan seberapa besar partisipasi transaksi (Jasa Usaha) anggota tersebut, bukan sekadar besaran uang yang ia endapkan (Jasa Modal).",
    90: "**Teks 5 (Untuk Soal 91-95)**\n\nDalam rangka meningkatkan skala ekonomi, sebuah Koperasi Unit Desa (KUD) berencana melakukan ekspansi dengan membuka unit usaha pabrik penggilingan padi terpadu (RMU). Namun, ekspansi fisik semacam ini menuntut pengeluaran belanja modal (*Capital Expenditure*) yang masif. Sebelum direalisasikan, manajer koperasi dituntut untuk menyusun *Feasibility Study* (Studi Kelayakan) yang komprehensif. Kajian ini harus membedah kelayakan dari berbagai sudut: mulai dari ketersediaan bahan baku di tingkat lokal, proyeksi *Return on Investment* (ROI), hingga strategi penetrasi pasar. Mengabaikan tahapan ini berisiko menciptakan *sunk cost* dan mengganggu stabilitas keuangan inti koperasi.",
    95: "**Teks 6 (Untuk Soal 96-100)**\n\nDinamika organisasi koperasi tidak luput dari konflik internal, baik antar-anggota maupun antara anggota dengan jajaran pengurus. Salah satu pemicu utama konflik biasanya terkait dugaan malapraktik manajerial atau *fraud* pelaporan keuangan. Dalam situasi krisis ini, Dewan Pengawas dituntut menjadi instrumen resolusi yang netral. Mereka berhak menunjuk auditor independen untuk melakukan investigasi menyeluruh guna memastikan asas transparansi. Jika konflik ini gagal dimanajemen dengan baik, risikonya bukan sekadar perombakan pengurus, melainkan hilangnya *trust* (kepercayaan) yang dapat berujung pada *rush* atau penarikan modal besar-besaran oleh anggota."
}

# Parsing logika soal
questions = []
for line in raw_data.strip().split("\n"):
    parts = line.split("|")
    if len(parts) == 7:
        questions.append({
            "q": parts[0],
            "opts": parts[1:6],
            "ans_idx": int(parts[6])
        })

# Membuat Form Kuis
with st.form("quiz_verbal_lanjutan"):
    user_answers = []
    
    for i, item in enumerate(questions):
        # Pembagian Kategori Soal
        if i == 0:
            st.subheader("Bagian 1: Analogi Konsep Manajerial & Ekonomi (Soal 1-30)")
            st.caption("Fokus pada nalar logika mengenai korelasi antar-istilah dalam bisnis, keuangan, dan tata kelola koperasi.")
        elif i == 30:
            st.markdown("---")
            st.subheader("Bagian 2: Sinonim Istilah Profesional (Soal 31-50)")
            st.caption("Pilih persamaan makna dari kosakata bisnis dan kelembagaan.")
        elif i == 50:
            st.markdown("---")
            st.subheader("Bagian 3: Antonim Istilah Profesional (Soal 51-70)")
            st.caption("Pilih lawan kata yang paling tepat dari istilah operasional ekonomi.")
        elif i == 70:
            st.markdown("---")
            st.subheader("Bagian 4: Pemahaman Bacaan Analitis (Soal 71-100)")
            st.caption("Membaca kritis teks kebijakan, manajerial, dan strategi koperasi desa.")
            
        # Menampilkan Teks Bacaan Jika Ada
        if i in teks_bacaan:
            st.info(teks_bacaan[i])
            
        options_with_labels = [opt if opt.startswith(("A.", "B.", "C.", "D.", "E.")) else f"{chr(65+j)}. {opt}" for j, opt in enumerate(item["opts"])]
        
        ans = st.radio(item["q"], options_with_labels, index=None, key=f"v_adv_{i}")
        user_answers.append(ans)
        st.write("") 

    st.markdown("---")
    submitted = st.form_submit_button("Kumpulkan Jawaban & Cek Skor")

# Logika Penilaian
if submitted:
    score = 0
    salah = []
    
    for i, item in enumerate(questions):
        opt_text = item['opts'][item['ans_idx']]
        correct_option_label = opt_text if opt_text.startswith(("A.", "B.", "C.", "D.", "E.")) else f"{chr(65+item['ans_idx'])}. {opt_text}"
        
        if user_answers[i] == correct_option_label:
            score += 1
        else:
            salah.append({
                "no": i + 1,
                "jawaban_user": user_answers[i] if user_answers[i] else "Tidak diisi",
                "jawaban_benar": correct_option_label
            })
            
    st.success(f"📈 Skor Tes Verbal Lanjutan Kamu: {score} / 100")
    
    if score < 100:
        with st.expander("Lihat Analisis Jawaban Salah"):
            for err in salah:
                st.write(f"**Soal {err['no']}**")
                st.write(f"❌ Jawabanmu: {err['jawaban_user']}")
                st.write(f"✅ Seharusnya: {err['jawaban_benar']}")
                st.write("---")
