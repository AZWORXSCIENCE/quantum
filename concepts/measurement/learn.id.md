# Pengukuran Kuantum (Measurement)

- **ID Konsep Kanonis:** `quantum.fundamentals.measurement`
- **Versi:** `0.1.0` | **Tingkat:** Pemula (`beginner`) | **Validasi:** `L0`
- **Prasyarat:** `quantum.fundamentals.superposition`, `math.probability.discrete-intro`

## Tujuan Pembelajaran

Setelah mempelajari materi ini, Anda diharapkan mampu:
1. Menerapkan aturan Born dan postulat pengukuran proyektif untuk menghitung probabilitas hasil serta keadaan pasca-pengukuran.
2. Menghitung nilai ekspektasi (*nilai harap*), varians, dan simpangan baku dari operator Hermitian serta menguji ketaksetaraan ketidakpastian Robertson.
3. Membedakan sifat keterulangan pengukuran pada basis yang sama dengan gangguan pengukuran pada basis yang tidak saling kompatibel.
4. Memisahkan prediksi matematis yang teruji secara eksperimental dari perdebatan interpretasi mekanika kuantum yang belum tuntas.

## Penjelasan Intuitif

Dalam fisika klasik, mengukur panjang meja hanya "membaca" nilai yang sudah ada tanpa mengubah panjang meja itu. Dalam mekanika kuantum, pengukuran bersifat jauh lebih aktif: sebelum diukur dalam suatu basis, sistem yang berada dalam superposisi hanya memiliki **distribusi probabilitas** hasil pengukuran yang ditentukan oleh **aturan Born**. Setelah satu hasil teramati, keadaan kuantum diperbarui (diproyeksikan) ke keadaan eigen yang bersesuaian sehingga pengukuran ulang seketika pada basis yang sama pasti menghasilkan nilai yang sama.

## Definisi Istilah Penting

- **Observabel ($A$):** Besaran fisis terukur yang direpresentasikan oleh **operator Hermitian** ($A^\dagger = A$).
- **Nilai Eigen dan Keadaan Eigen:** Bilangan riil $a_k$ dan vektor tak-nol $|a_k\rangle$ yang memenuhi $A|a_k\rangle = a_k|a_k\rangle$. Hanya nilai eigen yang mungkin muncul sebagai hasil pengukuran.
- **Aturan Born:** Postulat dasar yang menyatakan probabilitas hasil $a_k$ adalah $P(a_k) = |\langle a_k|\psi\rangle|^2$.
- **Pengukuran Proyektif:** Pengukuran ideal yang memetakan keadaan awal $|\psi\rangle$ ke keadaan pasca-pengukuran ternormalisasi $P_k|\psi\rangle/\sqrt{P(a_k)}$ (jika $P(a_k) > 0$).
- **Nilai Ekspektasi ($\langle A\rangle$):** Rata-rata statistik hasil pengukuran atas banyak pengulangan sistem yang disiapkan identik.
- **Varians dan Ketidakpastian ($\Delta A$):** Ukuran sebaran hasil pengukuran, dengan $\Delta A = \sqrt{\langle A^2\rangle - \langle A\rangle^2} = \|(A - \langle A\rangle I)|\psi\rangle\|$.
- **Komutator ($[A, B]$):** Selisih $AB - BA$. Jika $[A, B] \neq 0$, kedua observabel tidak kompatibel dan tidak memiliki basis eigen bersama.

## Penjelasan Bilangan Kompleks

Operator observabel $A$ dapat memiliki elemen bilangan kompleks (misalnya matriks Pauli-$Y = \begin{pmatrix}0 & -i\\ i & 0\end{pmatrix}$), namun sifat **Hermitian** ($A_{jk} = A_{kj}^*$) menjamin secara matematis bahwa semua nilai eigen dan nilai ekspektasi $\langle\psi|A|\psi\rangle$ selalu berupa **bilangan riil**, sesuai dengan hasil pembacaan alat ukur di laboratorium.

## Penjelasan Notasi Kuantum

Operator proyeksi untuk keadaan eigen non-degenerat ditulis sebagai produk luar $P_k = |a_k\rangle\langle a_k|$. Ketika bekerja pada $|\psi\rangle$, hasilnya adalah $P_k|\psi\rangle = |a_k\rangle\langle a_k|\psi\rangle = c_k|a_k\rangle$. Untuk nilai ekspektasi, kita menulis "sandwich" bra-operator-ket $\langle\psi|A|\psi\rangle$.

## Analogi dengan Batasan yang Jelas

Anda dapat menganalogikan pengukuran berurutan dengan filter polarisasi cahaya: cahaya terpolarisasi vertikal melewati filter vertikal 100% (keterulangan), tetapi jika disisipi filter miring 45°, intensitas terbagi dan orientasi berubah sehingga filter vertikal berikutnya tidak lagi menerima 100% (gangguan pengukuran). **Batasannya:** pada tingkat foton tunggal, tidak ada sebagian foton yang lewat; setiap foton tunggal terdeteksi utuh secara probabilistik sesuai aturan Born.

## Penjelasan Persamaan Matematis

1. **Aturan Born:** $P(a_k) = |\langle a_k|\psi\rangle|^2$ dengan $\sum_k P(a_k) = 1$.
2. **Keadaan Pasca-Pengukuran:** $|\psi_{\text{pasca}}\rangle = \frac{P_k|\psi\rangle}{\sqrt{P(a_k)}}$ (hanya terdefinisi untuk $P(a_k) > 0$).
3. **Nilai Ekspektasi & Varians:** $\langle A\rangle = \langle\psi|A|\psi\rangle$, $(\Delta A)^2 = \|(A - \langle A\rangle I)|\psi\rangle\|^2$.
4. **Ketaksetaraan Ketidakpastian Robertson:** $\Delta A\,\Delta B \ge \frac{1}{2}|\langle\psi|[A, B]|\psi\rangle|$.

## Contoh Perhitungan Langkah demi Langkah

**Contoh 1 (Nilai Ekspektasi, Varians, dan Pengukuran Berurutan):** Diberikan $|\psi\rangle = 0{,}6|0\rangle + 0{,}8i|1\rangle$ dan observabel $Z = \begin{pmatrix}1 & 0\\ 0 & -1\end{pmatrix}$.
- **Langkah 1 (Probabilitas):** $P(+1) = |0{,}6|^2 = 0{,}36$ dan $P(-1) = |0{,}8i|^2 = 0{,}64$.
- **Langkah 2 (Nilai Ekspektasi):** $\langle Z\rangle = (+1)(0{,}36) + (-1)(0{,}64) = -0{,}28$.
- **Langkah 3 (Varians & Simpangan Baku):** Karena $Z^2 = I$, maka $\langle Z^2\rangle = 1$. Varians $\mathrm{Var}(Z) = 1 - (-0{,}28)^2 = 1 - 0{,}0784 = 0{,}9216$, dan $\Delta Z = \sqrt{0{,}9216} = 0{,}96$.
- **Langkah 4 (Keadaan Pasca-Pengukuran):** Jika hasil -1 (indeks 1) diperoleh, $P_1|\psi\rangle = 0{,}8i|1\rangle$, lalu dibagi $\sqrt{0{,}64} = 0{,}8$ menghasilkan $i|1\rangle$ (secara fisis setara dengan $|1\rangle$).

**Contoh 2 (Gangguan Basis Tak-Kompatibel):** Mulai dari $|0\rangle$, ukur pada basis-$X$, peroleh $|+\rangle$ (probabilitas 0,5), lalu ukur kembali pada basis-$Z$. Probabilitas basis-$Z$ berubah dari `[1; 0]` menjadi `[0,5; 0,5]`.

## Hubungan dengan Matematika, Fisika, dan Kimia

- **Matematika:** Setelah basis pengukuran ditetapkan, distribusi peluang hasil mematuhi aksioma peluang diskrit, lengkap dengan rata-rata dan varians.
- **Fisika:** Relasi ketidakpastian Heisenberg–Robertson menjelaskan stabilitas dasar sistem kuantum dan eksperimen Stern–Gerlach bertingkat.
- **Kimia:** Spektroskopi atom dan molekul mengukur nilai eigen energi diskrit dari operator Hamiltonian sistem elektron.

## Kesalahan Pemahaman Umum

1. **Mengira nilai ekspektasi pasti dapat terukur dalam satu kali percobaan:** Salah. Nilai $\langle Z\rangle = -0{,}28$ adalah rata-rata banyak percobaan; tiap pengukuran tunggal hanya memberi +1 atau -1.
2. **Mengira kesadaran manusia yang meruntuhkan fungsi gelombang:** Salah. Formalisme kuantum tidak memerlukan kesadaran pengamat; interaksi fisik antara sistem dan detektorlah yang menjadi konteks pengukuran.
3. **Menganggap salah satu interpretasi runtuhan sebagai fakta mutlak:** Prediksi statistik aturan Born teruji sangat presisi, tetapi mekanisme ontologis "masalah pengukuran" masih menjadi topik diskusi ilmiah terbuka.

## Latihan Konseptual

1. Mengapa keadaan pasca-pengukuran tidak terdefinisi untuk hasil dengan probabilitas $P(a_k) = 0$?
2. Jika suatu sistem sudah berada pada keadaan eigen $|0\rangle$ dari operator $Z$, berapakah $\Delta Z$? Apakah hal ini melanggar prinsip ketidakpastian Robertson terhadap $X$ dan $Y$?

## Latihan Numerik

1. Untuk keadaan $|0\rangle$, hitung $\Delta X$, $\Delta Y$, dan batas bawah Robertson $\frac{1}{2}|\langle 0|[X, Y]|0\rangle|$ (gunakan $[X, Y] = 2iZ$).
2. Suatu keadaan $|+\rangle = \frac{1}{\sqrt{2}}(|0\rangle + |1\rangle)$ diukur dalam basis-$Z$ dan diperoleh hasil 1. Tentukan probabilitas hasil tersebut, keadaan pasca-pengukuran, dan probabilitas jika segera diukur kembali pada basis-$X$.

## Jawaban dan Pembahasan

- **Konseptual 1:** Hasil berprobabilitas nol secara matematis mustahil terjadi pada model ideal, dan rumus proyeksi membagi dengan $\sqrt{P(a_k)} = 0$ yang tak terdefinisi.
- **Konseptual 2:** Pada $|0\rangle$, $\Delta Z = 0$. Ini tidak melanggar Robertson karena untuk pasangan $(Z, X)$, $[Z, X] = 2iY$ dan $\langle 0|Y|0\rangle = 0$, sehingga ruas kiri dan kanan keduanya bernilai 0 ($0 \ge 0$).
- **Numerik 1:** Pada $|0\rangle$, $\langle X\rangle = 0$ dan $\langle X^2\rangle = 1 \implies \Delta X = 1$; demikian pula $\Delta Y = 1$, sehingga $\Delta X\,\Delta Y = 1$. Sementara $\frac{1}{2}|\langle 0|2iZ|0\rangle| = |i(1)| = 1$. Pertidaksamaan terpenuhi ketat ($1 \ge 1$).
- **Numerik 2:** $P(1) = |1/\sqrt{2}|^2 = 0{,}5$. Keadaan pasca-pengukuran adalah $|1\rangle$. Pengukuran berikutnya pada basis-$X$ menghasilkan $P(+) = |\langle +|1\rangle|^2 = 0{,}5$ dan $P(-) = |\langle -|1\rangle|^2 = 0{,}5$.

## Kesimpulan

Pengukuran proyektif menghubungkan vektor keadaan dengan probabilitas hasil melalui aturan Born dan operator Hermitian. Keterulangan pada basis sama, gangguan pada basis tak-kompatibel, serta batas ketidakpastian Robertson merupakan konsekuensi matematis langsung ruang Hilbert yang terpisah dari perdebatan interpretasi filosofis.
