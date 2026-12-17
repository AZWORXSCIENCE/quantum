# Superposisi Kuantum (Superposition)

- **ID Konsep Kanonis:** `quantum.fundamentals.superposition`
- **Versi:** `0.1.0` | **Tingkat:** Pemula (`beginner`) | **Validasi:** `L0`
- **Prasyarat:** `quantum.fundamentals.quantum-states`, `math.geometry.vectors-2d`

## Tujuan Pembelajaran

Setelah mempelajari materi ini, Anda diharapkan mampu:
1. Menjelaskan prinsip superposisi sebagai kombinasi linear kompleks dari vektor-vektor keadaan kuantum.
2. Menghitung syarat normalisasi superposisi untuk keadaan ortogonal maupun tak-ortogonal.
3. Menunjukkan bagaimana fase relatif menghasilkan interferensi konstruktif dan destruktif pada probabilitas pengukuran.
4. Membedakan superposisi koheren dengan ketidaktahuan probabilistik klasik serta menghindari miskonsepsi populer tentang "berada di dua keadaan klasik sekaligus".

## Penjelasan Intuitif

Bayangkan sebuah vektor pada bidang datar 2D yang menunjuk ke arah timur laut (45°). Apakah vektor itu "sekaligus menunjuk ke utara dan ke timur"? Tidak—ia menunjuk ke satu arah tunggal yang pasti, tetapi ketika kita menguraikannya pada sumbu Utara–Timur, vektor tersebut merupakan kombinasi dari komponen utara dan komponen timur.

Prinsip yang sama berlaku pada **superposisi kuantum**, tetapi di dalam ruang vektor kompleks. Keadaan $|+\rangle = \frac{1}{\sqrt{2}}(|0\rangle + |1\rangle)$ adalah **satu keadaan kuantum tunggal yang terdefinisi jelas**, bukan benda klasik yang membelah diri menjadi 0 dan 1 sekaligus. Keistimewaan kuantum muncul karena koefisiennya berupa bilangan kompleks: ketika dua jalur amplitudo bergabung, tanda dan sudut fasenya menentukan apakah probabilitasnya saling menguatkan (**interferensi konstruktif**) atau saling meniadakan (**interferensi destruktif**).

## Definisi Istilah Penting

- **Superposisi:** Kombinasi linear $|\psi\rangle = c_1|\psi_1\rangle + c_2|\psi_2\rangle$ dari vektor keadaan kuantum dengan koefisien kompleks $c_1, c_2$.
- **Ketergantungan Basis (*Basis Dependence*):** Status suatu keadaan sebagai "keadaan basis" atau "superposisi" bergantung pada basis yang dipilih. Misalnya $|0\rangle$ adalah keadaan basis pada basis-$Z$, tetapi merupakan superposisi seimbang $\frac{1}{\sqrt{2}}(|+\rangle + |-\rangle)$ pada basis-$X$.
- **Superposisi Koheren:** Keadaan murni dengan hubungan fase relatif yang terdefinisi pasti sehingga mampu menghasilkan interferensi.
- **Campuran Inkoheren (Ketidaktahuan Klasik):** Keadaan statistik ketika kita hanya tahu sistem disiapkan sebagai $|0\rangle$ atau $|1\rangle$ dengan probabilitas tertentu tanpa hubungan fase koheren.
- **Interferensi Konstruktif dan Destruktif:** Penambahan atau pengurangan probabilitas hasil pengukuran akibat suku silang amplitudo kompleks.

## Penjelasan Bilangan Kompleks

Pada superposisi $|\psi\rangle = \cos(\theta/2)|0\rangle + e^{i\varphi}\sin(\theta/2)|1\rangle$, faktor $e^{i\varphi} = \cos\varphi + i\sin\varphi$ memiliki panjang $|e^{i\varphi}| = 1$. Oleh karena itu, mengubah sudut fase relatif $\varphi$ **tidak** mengubah probabilitas pada basis komputasi ($|0\rangle, |1\rangle$), tetapi mengubah nilai $\mathrm{Re}(\alpha^*\beta) = \frac{1}{2}\sin\theta\cos\varphi$ yang langsung menentukan probabilitas pada basis-$X$.

## Penjelasan Notasi Kuantum

Selain basis komputasi $\{|0\rangle, |1\rangle\}$, kita menggunakan basis Hadamard (basis-$X$):
$$|+\rangle = \frac{1}{\sqrt{2}}(|0\rangle + |1\rangle), \qquad |-\rangle = \frac{1}{\sqrt{2}}(|0\rangle - |1\rangle).$$
Untuk mengubah keadaan $|\psi\rangle = \alpha|0\rangle + \beta|1\rangle$ ke basis-$X$, kita hitung komponen $c_+ = \langle +|\psi\rangle = \frac{\alpha+\beta}{\sqrt{2}}$ dan $c_- = \langle -|\psi\rangle = \frac{\alpha-\beta}{\sqrt{2}}$.

## Analogi dengan Batasan yang Jelas

Analogi penguraian vektor 2D pada sumbu yang diputar membantu memahami **ketergantungan basis** secara akurat. Analogi interferensi riak air juga membantu memahami penguatan dan peniadaan fase. Namun, **batasannya harus jelas**:
1. Tidak ada medium fisik yang bergetar seperti air; yang berinterferensi adalah **amplitudo probabilitas** satu partikel tunggal.
2. Saat pengukuran dilakukan pada sistem satu-kubit, detektor selalu mencatat **satu** hasil diskrit (0 atau 1), tidak pernah setengah-0 dan setengah-1.

## Penjelasan Persamaan Matematis

1. **Kuadrat Norma Superposisi Umum:**
$$\|c_1|\psi_1\rangle + c_2|\psi_2\rangle\|^2 = |c_1|^2\|\psi_1\|^2 + |c_2|^2\|\psi_2\|^2 + 2\,\mathrm{Re}\!\left(c_1^* c_2 \langle\psi_1|\psi_2\rangle\right).$$
Jika $|\psi_1\rangle$ dan $|\psi_2\rangle$ ortogonal ($\langle\psi_1|\psi_2\rangle = 0$), suku silang hilang. Jika tak-ortogonal, suku silang ikut menentukan faktor normalisasi.
2. **Probabilitas pada Basis-$X$:**
$$P(+) = |\langle +|\psi\rangle|^2 = \frac{1}{2}(|\alpha|^2 + |\beta|^2) + \mathrm{Re}(\alpha^*\beta).$$
Pada campuran klasik 50/50 antara $|0\rangle$ dan $|1\rangle$, suku interferensi $\mathrm{Re}(\alpha^*\beta)$ tidak ada sehingga $P_{\text{klasik}}(+) = 0{,}5$ selalu tetap.

## Contoh Perhitungan Langkah demi Langkah

**Contoh 1 (Efek Fase Relatif):** Bandingkan $|+\rangle$ ($\varphi = 0$) dan $|-\rangle$ ($\varphi = \pi$) saat diukur pada basis-$X$.
- Untuk $|+\rangle$: $\alpha = 1/\sqrt{2}, \beta = 1/\sqrt{2}$. Suku interferensi $\mathrm{Re}(\alpha^*\beta) = +0{,}5$. Maka $P(+) = 0{,}5 + 0{,}5 = 1{,}0$ (konstruktif penuh) dan $P(-) = 0{,}5 - 0{,}5 = 0{,}0$ (destruktif penuh).
- Untuk $|-\rangle$: $\alpha = 1/\sqrt{2}, \beta = -1/\sqrt{2}$. Suku interferensi $\mathrm{Re}(\alpha^*\beta) = -0{,}5$. Maka $P(+) = 0{,}5 - 0{,}5 = 0{,}0$ dan $P(-) = 0{,}5 + 0{,}5 = 1{,}0$.

**Contoh 2 (Normalisasi Keadaan Tak-Ortogonal):** Gabungkan $|0\rangle$ dan $|+\rangle$ dengan $c_1 = c_2 = 1$.
- **Langkah 1:** Hitung $\langle 0|+\rangle = 1/\sqrt{2}$.
- **Langkah 2:** Kuadrat norma $= 1^2(1) + 1^2(1) + 2(1/\sqrt{2}) = 2 + \sqrt{2} \approx 3{,}414214$.
- **Langkah 3:** Keadaan ternormalisasi $|\psi\rangle = \frac{1 + 1/\sqrt{2}}{\sqrt{2+\sqrt{2}}}|0\rangle + \frac{1/\sqrt{2}}{\sqrt{2+\sqrt{2}}}|1\rangle \approx 0{,}923880|0\rangle + 0{,}382683|1\rangle$.

## Hubungan dengan Matematika, Fisika, dan Kimia

- **Matematika:** Memperluas penjumlahan vektor 2D dan rotasi basis ke ruang vektor kompleks.
- **Fisika:** Eksperimen elektron tunggal Tonomura dkk. (1989) membuktikan pola interferensi terbentuk meski elektron melewati alat satu per satu.
- **Kimia:** Hibridisasi orbital atom ($sp, sp^2, sp^3$) dan teori orbital molekul (LCAO) adalah penerapan langsung superposisi kuantum pada elektron dalam ikatan kimia.

## Kesalahan Pemahaman Umum

1. **Mitos "superposisi memungkinkan penyimpanan informasi tak terbatas dalam satu kubit":** Salah. Meski $\theta$ dan $\varphi$ kontinu, batas Holevo menyatakan satu kubit hanya dapat menghasilkan paling banyak 1 bit informasi klasik saat diukur tanpa keterbelitan awal.
2. **Mitos "superposisi sama dengan koin yang sedang ditutup tangan":** Salah. Koin tertutup adalah ketidaktahuan klasik (campuran inkoheren) tanpa suku interferensi; superposisi koheren menunjukkan interferensi yang terukur pada basis lain.
3. **Mitos "kita bisa mengamati 0 dan 1 secara bersamaan":** Salah. Pengukuran proyeksi selalu memberi satu hasil klasik tunggal.

## Latihan Konseptual

1. Mengapa keadaan $|0\rangle$ tetap dapat disebut sebagai keadaan superposisi dalam sudut pandang basis-$X$?
2. Jika sebuah sistem berada dalam keadaan $|+i\rangle = \frac{1}{\sqrt{2}}(|0\rangle + i|1\rangle)$, mengapa probabilitas pengukurannya pada basis-$X$ sama dengan campuran klasik 50/50 ($P(+) = P(-) = 0{,}5$), padahal $|+i\rangle$ adalah superposisi koheren?

## Latihan Numerik

1. Untuk $|\psi\rangle = \frac{1}{\sqrt{2}}(|0\rangle + e^{i\pi/3}|1\rangle)$, hitung suku interferensi $\mathrm{Re}(\alpha^*\beta)$, $P(+)$, dan $P(-)$.
2. Hitung kuadrat norma dari kombinasi linear $|+\rangle - |+\rangle$ menggunakan rumus umum suku silang, dan jelaskan maknanya.

## Jawaban dan Pembahasan

- **Konseptual 1:** Karena $|0\rangle = \frac{1}{\sqrt{2}}(|+\rangle + |-\rangle)$. Sifat "superposisi" bukan label mutlak sebuah keadaan, melainkan bergantung pada basis penguraian.
- **Konseptual 2:** Untuk $|+i\rangle$, $\alpha^*\beta = (1/\sqrt{2})(i/\sqrt{2}) = i/2$, yang murni imajiner sehingga $\mathrm{Re}(\alpha^*\beta) = 0$. Koherensi $|+i\rangle$ tetap ada dan akan terlihat sebagai interferensi konstruktif penuh ($P(+i) = 1$) jika diukur pada basis-$Y$.
- **Numerik 1:** $\alpha^*\beta = \frac{1}{2}e^{i\pi/3} = \frac{1}{2}(\cos\frac{\pi}{3} + i\sin\frac{\pi}{3}) = \frac{1}{4} + i\frac{\sqrt{3}}{4}$. Jadi $\mathrm{Re}(\alpha^*\beta) = 0{,}25$, $P(+) = 0{,}5 + 0{,}25 = 0{,}75$, dan $P(-) = 0{,}5 - 0{,}25 = 0{,}25$.
- **Numerik 2:** $c_1 = 1, c_2 = -1, \langle +|+\rangle = 1$. Maka $\| |+\rangle - |+\rangle \|^2 = 1 + 1 + 2(1)(-1)(1) = 0$. Ini menunjukkan interferensi destruktif total yang menghasilkan vektor nol (bukan keadaan fisik).

## Kesimpulan

Superposisi adalah kombinasi linear kompleks dari vektor keadaan yang mempertahankan koherensi fase relatif. Fase relatif tersebut menciptakan interferensi konstruktif dan destruktif pada basis yang tepat, membedakan mekanika kuantum secara tajam dari ketidaktahuan probabilistik klasik.
